package NativeContextReference {
    doc /* Synthetic qualification only. Context ownership is distinct from the
        system boundary. Case actor parameters bind to existing participant roles. */

    part def InspectionUnit;
    part def Maintainer;
    part def ForecastService;
    part def Rainfall;
    part def Sensor;

    part def InspectionUnitImplementation :> InspectionUnit {
        part sensor : Sensor;
    }

    use case def Inspect {
        subject inspectedUnit : InspectionUnit;
        actor maintainer : Maintainer;
        actor forecast : ForecastService;
        actor environment : Rainfall;
        objective {
            doc /* The maintainer obtains the inspection outcome under the
                relevant forecast and environmental conditions. */
        }
    }

    part def InspectionContext {
        part unit : InspectionUnit;
        ref part maintainer : Maintainer;
        ref part forecastService : ForecastService;
        ref part rainfall : Rainfall;

        use case inspect : Inspect {
            subject :>> inspectedUnit = InspectionContext::unit;
            actor :>> maintainer = InspectionContext::maintainer;
            actor :>> forecast = InspectionContext::forecastService;
            actor :>> environment = InspectionContext::rainfall;
        }
    }

    part def WhiteBoxContext :> InspectionContext {
        part unitImplementation : InspectionUnitImplementation :>> unit;
    }

    part context : InspectionContext;
    part owner : Maintainer;

    concern inspectionAvailability {
        subject inspectedUnit : InspectionUnit = context.unit;
        stakeholder interestedOwner : Maintainer = NativeContextReference::owner;
        doc /* The owner needs inspection availability. This is a concern,
            not an asserted product verification result. */
    }
}
