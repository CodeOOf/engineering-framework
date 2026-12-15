package Concepts {
    doc /* Synthetic concepts for a bounded connectivity qualification, not an operating design. */

    part def Station;
    part def Resource;
    part def Consumer {
        ref part input : Resource;
        ref part peer : Consumer;
    }
    part def Adapter {
        ref part upstream : Resource;
    }
    part def ProvidedResource :> Resource {
        ref part provider : Adapter;
    }
    part def AlternativeResource;
}
