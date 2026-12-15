package Fixture {
    private import Concepts::*;

    part context {
        doc /* The external resource belongs to the context, outside the selected station. */
        part external : Resource;
        part station : Station {
            doc /* System root. Two independent consumers share the primary resource, not its spare. */
            part primary : ProvidedResource {
                ref part :>> provider = adapter;
            }
            part spare : Resource;
            part adapter : Adapter {
                ref part :>> upstream = external;
            }
            part a : Consumer {
                ref part :>> input = primary;
                ref part :>> peer = b;
            }
            part b : Consumer {
                ref part :>> input = primary;
                ref part :>> peer = a;
            }
        }
    }
}
