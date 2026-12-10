package MethodologyContextReference {
    private import SYSMOD::*;
    doc /* Synthetic qualification only. SYSMOD metadata tags classify context
        roles; native case actor memberships and typed bindings remain separate. */

    part def InspectionUnit;
    part def Maintainer;
    part def ForecastService;
    part def Rainfall;
    part def Sensor;
    part def InspectionUnitImplementation :> InspectionUnit {
        part sensor : Sensor;
    }

    #systemUseCase use case def Inspect {
        subject inspectedUnit : InspectionUnit;
        actor maintainer : Maintainer;
        actor forecast : ForecastService;
        actor environment : Rainfall;
        attribute :>> ucTrigger = "The maintainer requests an inspection.";
        attribute :>> ucResult = "An inspection outcome is available.";
    }

    #systemContext part def InspectionContext {
        #system part unit : InspectionUnit :>> soi;
        #user part maintainer : Maintainer :> actors;
        #externalSystem part forecastService : ForecastService :> actors;
        #environmentalEffect part rainfall : Rainfall :> actors;
        use case inspect : Inspect {
            subject :>> inspectedUnit :> unit;
            actor :>> maintainer = InspectionContext::maintainer;
            actor :>> forecast = InspectionContext::forecastService;
            actor :>> environment = InspectionContext::rainfall;
        }
    }

    part def WhiteBoxContext :> InspectionContext {
        #system part unitImplementation : InspectionUnitImplementation :>> unit;
    }

    #extendedStakeholder part def InspectionOwner {
        attribute :>> categories = StakeholderCategoryKind::requirementOwner;
    }
    #extendedConcern concern def InspectionAvailability {
        subject inspectedUnit : InspectionUnit;
        stakeholder interestedOwner : InspectionOwner;
    }

    part context : InspectionContext;
    part owner : InspectionOwner;
    concern need : InspectionAvailability {
        subject :>> inspectedUnit = context.unit;
        stakeholder :>> interestedOwner = MethodologyContextReference::owner;
    }
}
