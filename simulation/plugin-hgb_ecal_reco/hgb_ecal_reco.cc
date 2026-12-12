// hgb_ecal_reco: the ecal loop's JANA plugin (ecal-loop.md).
//
// Holds the event record processor hgb_ecal_dump and, as the loop builds them, the shower factories of the new
// methods: DECALShower and DFCALShower with the tags ILRECO (island library) and AI (network), each attaching a
// hgb::DShowerHitShares to its showers. Select a method for the downstream code with -PDEFTAG:DFCALShower=<tag>
// and -PDEFTAG:DECALShower=<tag>.
#include <JANA/JApplication.h>
#include <JANA/JFactoryGenerator.h>

#include "AiFactory.h"
#include "IlrecoFactories.h"
#include "JEventProcessor_hgb_ecal_dump.h"

extern "C" {
void InitPlugin(JApplication* app) {
    InitJANAPlugin(app);
    app->Add(new JFactoryGeneratorT<DIlrecoShower_factory>());
    app->Add(new JFactoryGeneratorT<DECALShower_factory_ILRECO>());
    app->Add(new JFactoryGeneratorT<DFCALShower_factory_ILRECO>());
    app->Add(new JFactoryGeneratorT<DIlrecoShower_factory_AI>());
    app->Add(new JFactoryGeneratorT<DECALShower_factory_AI>());
    app->Add(new JFactoryGeneratorT<DFCALShower_factory_AI>());
    app->Add(new JEventProcessor_hgb_ecal_dump());
}
}
