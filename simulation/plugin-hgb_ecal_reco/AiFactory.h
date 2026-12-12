// The AI method of the ecal loop as a JANA factory (ecal-loop.md, The network inside a factory; Phase 4a).
//
// DIlrecoShower:AI is made from the hits the ILRECO method sees (the same selection, inherited), the network's shares
// (EcalNet, weights of kit/export/313_export_weights.py) and the assembly of kit/nets/310_ecal_net.py: a cell
// whose summed taken energy S exceeds SHOWER_MIN is a shower, at the log-weighted centroid of its taken energies,
// with energy S times the calibration of its detector. DECALShower:AI and DFCALShower:AI convert the list.
//
// Parameters (-PAI:<NAME>=<value>):
//   WEIGHTS      network file (.ecalnet); required
//   CALIB        calibration table (.txt of 211_ilreco_calibrate.py run on AI showers); empty = S uncorrected
//   SHOWER_MIN   cell energy that makes a shower, GeV (0.05)
//   LOG_W0       log-weight offset of the centroid (4.0)
//   XJOIN_CM     boundary join (assembly "+xjoin" of 310_ecal_net.py): after the assembly (and "+out"), a crystal
//                shower and a glass shower closer than this on the face are joined into one, closest pairs first; 0 (the
//                default) = off, every output as before. The accepted value is 4 (P2j).
#ifndef _AiFactory_h_
#define _AiFactory_h_

#include <memory>

#include "EcalNet.h"
#include "IlrecoFactories.h"

class DIlrecoShower_factory_AI : public DIlrecoShower_factory {
public:
    DIlrecoShower_factory_AI() { SetTag("AI"); }
    void Init() override;
    void Process(const std::shared_ptr<const JEvent>& event) override;

private:
    std::string WEIGHTS, AI_CALIB;
    double SHOWER_MIN = 0.05, LOG_W0 = 4.0, RELMAX_FRACTION = 0.3, OUTSIDE_RADIUS = 8.0, COHERE_OVERLAP = 0.5, XJOIN_CM = 0.0;
    std::string ASSEMBLY = "threshold";
    std::unique_ptr<hgb::EcalNet> m_net;
};

#endif
