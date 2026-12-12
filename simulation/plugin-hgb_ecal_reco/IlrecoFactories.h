// The ILRECO method of the ecal loop as JANA factories (ecal-loop.md, The three reconstructions; Phase 3).
//
//   DIlrecoShower_factory          per event: ilreco on the crystal grid and on the glass grid, energies and errors
//                                  from the simulation calibration, shares of every hit, stitching of the two grids
//   DECALShower_factory_ILRECO     the crystal showers of that list as DECALShower:ILRECO
//   DFCALShower_factory_ILRECO     the glass and merged showers as DFCALShower:ILRECO
// Every shower carries a hgb::DShowerHitShares and a cluster with its hits (DParticleID reads the cluster of a matched
// shower). The offline route 210_ilreco_offline.py implements the same rules; the two must agree.
//
// Parameters (-PILRECO:<NAME>=<value>), defaults equal to 210_ilreco.yaml:
//   CALIB           calibration table (kit/infer/211_ilreco_calibrate.py, .txt); empty = raw ilreco energies and
//                   the error parametrisation below
//   PROFILE_DIR     folder of prof_pwo.dat and prof_lg.dat (the ilreco clone's data/)
//   MIN_HIT_E       hit threshold, GeV (0.010)
//   TIME_WINDOW     hits within this of the event's highest-energy hit of the same detector, ns (10)
//   STITCHING       0 = separate grids, 1 = separate and merge (s1), 2 = s1 with the merged energy from the taken hit
//                   energies, calibrated once (s1b, EF5; the choice of Phase 3; default 1 until the parameter files say 2)
//   MERGE_RADIUS    stitching 1: crystal and glass showers closer than this on the glass face merge, cm (8.94)
#ifndef _IlrecoFactories_h_
#define _IlrecoFactories_h_

#include <JANA/JFactoryT.h>

#include <ECAL/DECALShower.h>
#include <FCAL/DFCALShower.h>

#include <map>
#include <memory>
#include <string>
#include <vector>

#include "DIlrecoShower.h"
#include "IlrecoGrid.h"

namespace hgb {
inline const char* kIlrecoTag = "ILRECO";
}

class DIlrecoShower_factory : public JFactoryT<hgb::DIlrecoShower> {
public:
    DIlrecoShower_factory() { SetFactoryFlag(REGENERATE); }
    void Init() override;
    void BeginRun(const std::shared_ptr<const JEvent>& event) override;
    void Process(const std::shared_ptr<const JEvent>& event) override;

    struct CalibBin { double logE, scale, sigma_E_rel, sigma_x_cm; };
    struct Grid {
        int detector;                              // 1 crystals, 2 glass
        int n_cols, n_rows;
        std::unique_ptr<hgb::IlrecoGrid> ilreco;
        std::vector<double> centre_x, centre_y;    // block centre per (row, col), cm
        double pitch_x = 0, pitch_y = 0;           // cm per cell
        std::vector<unsigned char> exists;         // cell mask
        std::vector<unsigned char> bad;            // CCDB bad blocks of the run
        double face_z, depth_a, depth_b;           // z = face + a + b ln(E/GeV)
        double stoch, constant, noise, pos_p0, pos_p1, time_ns;   // errors without calibration
        std::vector<CalibBin> calib;
    };

    // one hit per block (nearest the RF bunch time plus the detector's HIT_T_OFFSET among those above MIN_HIT_E), good and existing blocks, within
    // TIME_WINDOW of the event's highest hit of the same detector: the hits both new methods see
    struct BlockHit { int row, col; double E, t; const JObject* source; };
    void SelectHits(const std::shared_ptr<const JEvent>& event, std::vector<BlockHit> blocks[2]) const;

protected:
    std::string CALIB, PROFILE_DIR = "ilreco/data";   // the data/ folder of an ilreco clone (-PILRECO:PROFILE_DIR)
    double MIN_HIT_E = 0.010, TIME_WINDOW = 10.0, MERGE_RADIUS = 8.94;
    // expected hit time after the RF bunch time per detector (flight from the target, about 6 m; measured median of
    // hits above 0.1 GeV, data and simulation: crystals 19.0 / 20.5 ns, glass 21.5 / 21.1 ns)
    double HIT_T_OFFSET_ECAL = 20.0, HIT_T_OFFSET_FCAL = 21.3;
    int STITCHING = 1;
    Grid m_grid[2];
    int m_run = -1;
};

// DECALShower and DFCALShower from a method's DIlrecoShower list (the engine factory of tag `source`)
class DECALShower_factory_FromMethod : public JFactoryT<DECALShower> {
public:
    DECALShower_factory_FromMethod(const char* tag, const char* source) : m_source(source) { SetTag(tag); SetFactoryFlag(REGENERATE); }
    void Process(const std::shared_ptr<const JEvent>& event) override;
private:
    std::string m_source;
};
class DFCALShower_factory_FromMethod : public JFactoryT<DFCALShower> {
public:
    DFCALShower_factory_FromMethod(const char* tag, const char* source) : m_source(source) { SetTag(tag); SetFactoryFlag(REGENERATE); }
    void Process(const std::shared_ptr<const JEvent>& event) override;
private:
    std::string m_source;
};
class DECALShower_factory_ILRECO : public DECALShower_factory_FromMethod { public: DECALShower_factory_ILRECO() : DECALShower_factory_FromMethod("ILRECO", "") {} };
class DFCALShower_factory_ILRECO : public DFCALShower_factory_FromMethod { public: DFCALShower_factory_ILRECO() : DFCALShower_factory_FromMethod("ILRECO", "") {} };
class DECALShower_factory_AI : public DECALShower_factory_FromMethod { public: DECALShower_factory_AI() : DECALShower_factory_FromMethod("AI", "AI") {} };
class DFCALShower_factory_AI : public DFCALShower_factory_FromMethod { public: DFCALShower_factory_AI() : DFCALShower_factory_FromMethod("AI", "AI") {} };

#endif
