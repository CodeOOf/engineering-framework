// Copyright (c) 2026 CodeOOf. SPDX-License-Identifier: MIT
// Bounded synthetic-fixture qualification, not a general SysML connectivity validator.
import com.google.gson.GsonBuilder;
import java.io.InputStream;
import java.nio.file.Files;
import java.nio.file.Path;
import java.security.MessageDigest;
import java.util.ArrayDeque;
import java.util.ArrayList;
import java.util.Collections;
import java.util.IdentityHashMap;
import java.util.LinkedHashMap;
import java.util.LinkedHashSet;
import java.util.List;
import java.util.Locale;
import java.util.Map;
import java.util.Objects;
import java.util.Set;
import org.eclipse.emf.ecore.resource.Resource;
import org.eclipse.xtext.resource.IResourceServiceProvider;
import org.eclipse.xtext.util.CancelIndicator;
import org.eclipse.xtext.validation.CheckMode;
import org.omg.sysml.interactive.SysMLInteractive;
import org.omg.sysml.lang.sysml.*;

public final class ConnectivityProbe {
    record Finding(String file, String origin, String severity, String code, String message,
                   Integer line, Integer column) {}
    record Node(String identity, String kind, String file, String owner,
                boolean composite, boolean reference, List<String> effectiveTypes) {}
    record Edge(String source, String relationship, String target) {}
    record Binding(String feature, String expressionKind, String target,
                   boolean fixedOwnedValue, boolean reference, boolean composite) {}
    record Check(String criterion, boolean passed, String expected, String actual) {}
    record Walk(List<String> reached, Map<String, List<Edge>> paths, int repeatedTargets) {}

    static final class Refusal extends RuntimeException {
        Refusal(String message) { super(message); }
    }
    static final List<Check> checks = new ArrayList<>();
    static final List<Edge> edges = new ArrayList<>();
    static final List<Binding> bindings = new ArrayList<>();
    static final Map<Element, String> identities = new IdentityHashMap<>();
    static final Map<String, Element> elements = new LinkedHashMap<>();
    static final Map<Feature, Feature> targets = new IdentityHashMap<>();
    static Path sourceRoot;
    static Path libraryRoot;

    static String label(Element element) {
        if (element == null) return null;
        return identities.computeIfAbsent(element, value -> {
            String name = value.getQualifiedName();
            if (name != null && !name.isBlank()) return name;
            String fragment = value.eResource() == null ? "uncontained" : value.eResource().getURIFragment(value);
            return value.eClass().getName() + "#" + fragment;
        });
    }
    static String file(Resource resource) {
        if (resource == null) return null;
        if (resource.getURI().isFile()) {
            Path path = Path.of(resource.getURI().toFileString()).toAbsolutePath().normalize();
            if (path.startsWith(sourceRoot)) return sourceRoot.relativize(path).toString().replace('\\', '/');
            if (path.startsWith(libraryRoot)) return "library/" + libraryRoot.relativize(path).toString().replace('\\', '/');
        }
        return "library/" + resource.getURI().lastSegment();
    }
    static void check(String criterion, boolean passed, Object expected, Object actual) {
        checks.add(new Check(criterion, passed, String.valueOf(expected), String.valueOf(actual)));
    }
    static Element named(String identity) {
        Element element = elements.get(identity);
        if (element == null || element.eIsProxy()) throw new Refusal("Missing resolved fixture identity: " + identity);
        return element;
    }
    static Feature feature(String identity) {
        Element element = named(identity);
        if (!(element instanceof Feature result)) throw new Refusal("Fixture identity is not a feature: " + identity);
        return result;
    }
    static Feature child(Type owner, String name) {
        List<Feature> matches = owner.getOwnedFeature().stream().filter(f -> name.equals(f.getName())).toList();
        if (matches.size() != 1) throw new Refusal("Expected one owned feature " + label(owner) + "::" + name);
        return matches.getFirst();
    }
    static void edge(Element source, String relationship, Element target) {
        if (source == null || target == null || source.eIsProxy() || target.eIsProxy()) return;
        Edge value = new Edge(label(source), relationship, label(target));
        if (!edges.contains(value)) edges.add(value);
    }
    static boolean reference(Feature feature) {
        return feature instanceof Usage usage && usage.isReference();
    }
    static String digest(InputStream stream) throws Exception {
        if (stream == null) throw new IllegalStateException("Missing runtime class resource");
        try (stream) { return java.util.HexFormat.of().formatHex(MessageDigest.getInstance("SHA-256").digest(stream.readAllBytes())); }
    }
    static Map<String, String> runtimeClass(java.lang.Class<?> clazz) throws Exception {
        var source = clazz.getProtectionDomain().getCodeSource();
        String archive = source == null ? "unknown" : Path.of(source.getLocation().toURI()).getFileName().toString();
        return Map.of("class", clazz.getName(), "archive", archive, "classSHA256",
            digest(clazz.getResourceAsStream("/" + clazz.getName().replace('.', '/') + ".class")));
    }

    static void inspectGraph(List<Resource> resources) {
        var authored = Collections.newSetFromMap(new IdentityHashMap<Element, Boolean>());
        for (Resource resource : resources) {
            for (var iterator = resource.getAllContents(); iterator.hasNext();) {
                if (!(iterator.next() instanceof Element element)) continue;
                if (element instanceof PartDefinition || element instanceof PartUsage) {
                    authored.add(element);
                    Element previous = elements.putIfAbsent(label(element), element);
                    if (previous != null && previous != element) throw new Refusal("Duplicate native identity: " + label(element));
                }
            }
        }
        for (Element element : authored) {
            if (element instanceof Feature feature) {
                // Semantic part composition/reference-role ownership only; package containment is excluded.
                if (feature.getOwningType() instanceof PartUsage || feature.getOwningType() instanceof PartDefinition)
                    edge(feature.getOwningType(), feature.isComposite() ? "composite-part" : "reference-role", feature);
                for (FeatureTyping typing : feature.getOwnedTyping()) {
                    if (!typing.isImplied() && authored.contains(typing.getType())) edge(feature, "FeatureTyping", typing.getType());
                }
                for (Redefinition redef : feature.getOwnedRedefinition()) {
                    if (!redef.isImplied() && authored.contains(redef.getRedefinedFeature()))
                        edge(feature, "Redefinition", redef.getRedefinedFeature());
                }
                List<FeatureValue> values = feature.getOwnedRelationship().stream().filter(FeatureValue.class::isInstance)
                    .map(FeatureValue.class::cast).toList();
                if (!values.isEmpty()) {
                    FeatureValue value = values.size() == 1 ? values.getFirst() : null;
                    Expression expression = value == null ? null : value.getValue();
                    Element referent = expression instanceof FeatureReferenceExpression ref ? ref.getReferent() : null;
                    Feature target = referent instanceof Feature f && !f.eIsProxy() ? f : null;
                    boolean fixed = value != null && value.getFeatureWithValue() == feature && !value.isDefault() && !value.isInitial();
                    bindings.add(new Binding(label(feature), expression == null ? null : expression.eClass().getName(),
                        label(target), fixed, reference(feature), feature.isComposite()));
                    check("fixed-native-reference:" + label(feature), fixed && target != null && reference(feature) && !feature.isComposite(),
                        "one fixed owned FeatureValue on a non-composite reference, resolving to a native Feature", label(target));
                    if (fixed && target != null) {
                        targets.put(feature, target);
                        edge(feature, "FeatureValue:fixed-reference", target);
                    }
                }
            }
            if (element instanceof PartDefinition type) {
                for (Specialization specialization : type.getOwnedSpecialization()) {
                    if (!specialization.isImplied() && authored.contains(specialization.getGeneral()))
                        edge(type, specialization.eClass().getName(), specialization.getGeneral());
                }
            }
        }
    }

    static Walk walk(String root, boolean incoming) {
        var paths = new LinkedHashMap<String, List<Edge>>();
        var queue = new ArrayDeque<String>();
        paths.put(root, List.of()); queue.add(root);
        int repeated = 0;
        while (!queue.isEmpty()) {
            String current = queue.removeFirst();
            for (Edge edge : edges) {
                String from = incoming ? edge.target() : edge.source();
                String next = incoming ? edge.source() : edge.target();
                if (!from.equals(current)) continue;
                if (paths.containsKey(next)) { repeated++; continue; }
                var path = new ArrayList<>(paths.get(current)); path.add(edge);
                paths.put(next, List.copyOf(path)); queue.addLast(next);
            }
        }
        return new Walk(List.copyOf(paths.keySet()), paths, repeated);
    }

    static Map<String, Object> boundedChecks(boolean selectOrphan, int consumerCount) {
        Feature root = feature("Fixture::context::station");
        Feature primary = child(root, "primary"), spare = child(root, "spare");
        Feature adapter = child(root, "adapter"), a = child(root, "a"), b = child(root, "b");
        Feature external = feature("Fixture::context::external");
        Feature aInput = child(a, "input"), bInput = child(b, "input");
        Feature aPeer = child(a, "peer"), bPeer = child(b, "peer");
        Feature provider = child(primary, "provider"), upstream = child(adapter, "upstream");
        Element resource = named("Concepts::Resource"), consumer = named("Concepts::Consumer");
        Element provided = named("Concepts::ProvidedResource"), adapterDefinition = named("Concepts::Adapter");
        Element stationDefinition = named("Concepts::Station");
        var selected = new ArrayList<Element>(List.of(root, primary, spare, adapter, a, b, external,
            aInput, bInput, aPeer, bPeer, provider, upstream, resource, consumer, provided, adapterDefinition, stationDefinition));
        Feature c = consumerCount == 3 ? child(root, "c") : null;
        Feature cInput = c == null ? null : child(c, "input"), cPeer = c == null ? null : child(c, "peer");
        if (c != null) {
            selected.addAll(List.of(c, cInput, cPeer));
            check("third-consumer-distinct", c != a && c != b, "c differs by native identity from a and b", c != a && c != b);
            check("third-consumer-shared-type", c.getType().contains(consumer), "same Concepts::Consumer object", c.getType().stream().map(ConnectivityProbe::label).toList());
            check("c-input-identity", targets.get(cInput) == primary, label(primary), label(targets.get(cInput)));
            check("c-peer-identity", targets.get(cPeer) == a, label(a), label(targets.get(cPeer)));
        }
        if (selectOrphan) selected.add(named("Fixture::orphan"));
        check("distinct-occurrences", a != b && primary != spare, "a != b and primary != spare", a != b && primary != spare);
        check("shared-consumer-definition", a.getType().contains(consumer) && b.getType().contains(consumer),
            "both effective native types include the same Concepts::Consumer object", List.of(label(a), label(b)));
        List<Type> spareDeclared = spare.getOwnedTyping().stream().filter(t -> !t.isImplied()).map(FeatureTyping::getType).toList();
        check("authoritative-resource-definition", spareDeclared.size() == 1 && spareDeclared.getFirst() == resource,
            label(resource), spareDeclared.stream().map(ConnectivityProbe::label).toList());
        check("a-input-identity", targets.get(aInput) == primary, label(primary), label(targets.get(aInput)));
        check("b-input-identity", targets.get(bInput) == primary, label(primary), label(targets.get(bInput)));
        check("provider-binding", targets.get(provider) == adapter, label(adapter), label(targets.get(provider)));
        check("upstream-boundary", targets.get(upstream) == external, label(external), label(targets.get(upstream)));
        check("external-not-internal-composition", external.getOwningType() == root.getOwningType() && external.getOwningType() != root,
            "external is owned by context, outside station", label(external.getOwningType()));
        check("retained-peer-cycle", targets.get(aPeer) == b && targets.get(bPeer) == a,
            "a.peer -> b and b.peer -> a", List.of(String.valueOf(label(targets.get(aPeer))), String.valueOf(label(targets.get(bPeer)))));
        Walk outward = walk(label(root), false);
        for (Element element : selected)
            check("selected-root-path:" + label(element), outward.paths().containsKey(label(element)),
                "justified outward native path from " + label(root), outward.paths().get(label(element)));
        check("cycle-traversal-terminates", outward.repeatedTargets() > 0 && outward.reached().size() <= elements.size(),
            "identity-visited traversal retains relationships and terminates", outward.reached().size());
        Walk incoming = walk(label(primary), true);
        check("reverse-impact-both-consumers", incoming.paths().containsKey(label(aInput)) && incoming.paths().containsKey(label(bInput)),
            "both a.input and b.input are found by incoming traversal of unchanged directed relationships", incoming.reached());
        if (cInput != null) check("reverse-impact-third-consumer", incoming.paths().containsKey(label(cInput)), label(cInput), incoming.reached());
        Element alternative = named("Concepts::AlternativeResource");
        check("unselected-alternative-excluded", !selected.contains(alternative) && !outward.paths().containsKey(label(alternative)),
            "unselected alternative is not required to connect", label(alternative));
        var rows = new ArrayList<Node>();
        for (Element element : elements.values()) {
            Feature feature = element instanceof Feature f ? f : null;
            rows.add(new Node(label(element), element.eClass().getName(), file(element.eResource()), label(element.getOwner()),
                feature != null && feature.isComposite(), feature != null && reference(feature),
                feature == null ? List.of() : feature.getType().stream().map(ConnectivityProbe::label).toList()));
        }
        rows.sort(java.util.Comparator.comparing(Node::identity));
        return Map.of("root", label(root), "selected", selected.stream().map(ConnectivityProbe::label).toList(),
            "nodes", rows, "relationships", edges, "bindings", bindings, "outward", outward,
            "incomingImpact", incoming, "externalBoundary", label(external), "checks", checks);
    }

    static List<Map<String, String>> semanticFindings() {
        return checks.stream().filter(check -> !check.passed()).map(check -> {
            String code = check.criterion().startsWith("selected-root-path:") ? "disconnected-selection"
                : check.criterion().equals("authoritative-resource-definition") ? "authoritative-type-mismatch"
                : check.criterion().endsWith("-input-identity") || check.criterion().endsWith("-peer-identity") ? "wrong-binding"
                : "semantic-oracle-mismatch";
            return Map.of("code", code, "criterion", check.criterion(), "expected", check.expected(), "actual", check.actual());
        }).toList();
    }

    public static void main(String[] args) {
        var output = System.out;
        System.setOut(System.err);
        var report = new LinkedHashMap<String, Object>();
        report.put("scope", "Bounded synthetic native connectivity fixture; not a generic checker, simulation or whole-library certification");
        report.put("validationScope", "CheckMode.ALL on every fixture input resource; loaded libraries supply resolution/inherited semantics, not an independent all-library check");
        String phase = "arguments";
        int exit = 3;
        try {
            if ((args.length != 3 && args.length != 4) || !(args[2].equals("true") || args[2].equals("false")))
                throw new IllegalArgumentException("Expected toolchain, fixture directory, orphan selection boolean and optional consumer count");
            int consumerCount = args.length == 4 ? Integer.parseInt(args[3]) : 2;
            if (consumerCount != 2 && consumerCount != 3) throw new IllegalArgumentException("Consumer count must be two or three");
            Path library = Path.of(args[0]).resolve("sysml.library").toRealPath();
            libraryRoot = library;
            sourceRoot = Path.of(args[1]).toRealPath();
            phase = "native-load";
            var engine = SysMLInteractive.getInstance(); engine.setVerbose(false); engine.loadLibrary(library.toString());
            List<Path> paths;
            try (var files = Files.walk(sourceRoot)) {
                paths = files.filter(Files::isRegularFile).filter(p -> p.toString().endsWith(".sysml") || p.toString().endsWith(".kerml")).sorted().toList();
            }
            if (paths.isEmpty()) throw new IllegalArgumentException("No model inputs");
            var resources = new ArrayList<Resource>();
            for (Path path : paths) {
                Resource resource = engine.createResource(path.toString());
                try (var stream = Files.newInputStream(path)) { resource.load(stream, Map.of("ENCODING", "UTF-8")); }
                engine.addInputResource(resource); engine.addResourceToIndex(resource); resources.add(resource);
            }
            report.put("filesChecked", resources.stream().map(ConnectivityProbe::file).toList());
            phase = "native-validation";
            var diagnostics = new ArrayList<Finding>();
            for (Resource resource : resources) {
                var provider = IResourceServiceProvider.Registry.INSTANCE.getResourceServiceProvider(resource.getURI());
                if (provider == null) throw new IllegalStateException("Missing official native validator");
                for (var issue : provider.getResourceValidator().validate(resource, CheckMode.ALL, CancelIndicator.NullImpl)) {
                    String severity = issue.getSeverity().toString().toLowerCase(Locale.ROOT);
                    if (severity.equals("ignore")) continue;
                    String message = issue.getMessage().replace(sourceRoot.toString(), ".").replace(library.toString(), "library");
                    diagnostics.add(new Finding(file(resource), "fixture", severity, issue.getCode(), message, issue.getLineNumber(), issue.getColumn()));
                }
            }
            report.put("diagnostics", diagnostics);
            report.put("loadedResources", resources.getFirst().getResourceSet().getResources().stream().map(ConnectivityProbe::file).sorted().toList());
            var service = IResourceServiceProvider.Registry.INSTANCE.getResourceServiceProvider(resources.getFirst().getURI());
            var parser = service.get(org.eclipse.xtext.parser.IParser.class);
            report.put("runtimeClasses", List.of(runtimeClass(SysMLInteractive.class), runtimeClass(parser.getClass()), runtimeClass(resources.getFirst().getClass())));
            boolean rejected = diagnostics.stream().anyMatch(d -> d.severity().equals("error"));
            report.put("nativeStatus", rejected ? "rejected" : "passed");
            if (rejected) {
                report.put("status", "native_rejected"); report.put("semanticStatus", "not_run_after_native_failure"); exit = 1;
            } else {
                phase = "native-semantic-oracles";
                inspectGraph(resources); report.put("graph", boundedChecks(Boolean.parseBoolean(args[2]), consumerCount));
                boolean passed = checks.stream().allMatch(Check::passed);
                report.put("status", passed ? "passed" : "semantic_refused");
                report.put("semanticStatus", passed ? "passed" : "refused"); exit = passed ? 0 : 2;
            }
        } catch (Refusal refusal) {
            report.put("status", "semantic_refused"); report.put("semanticStatus", "refused");
            report.put("refusal", refusal.getMessage()); report.put("checks", checks); exit = 2;
        } catch (Throwable error) {
            report.put("status", "infrastructure_error"); report.put("phase", phase);
            report.put("errorClass", error.getClass().getName());
        }
        report.put("semanticFindings", semanticFindings());
        report.put("exitCode", exit);
        output.println(new GsonBuilder().disableHtmlEscaping().create().toJson(report));
        System.exit(exit);
    }
}
