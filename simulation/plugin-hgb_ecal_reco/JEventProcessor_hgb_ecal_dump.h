// hgb_ecal_dump: the event record of the ecal loop, one ROOT file per job.
//
// Per event: the calorimeter hit record (one entry per ECAL/FCAL block), the showers of every reconstruction method
// named in METHODS with the energy each takes from each block, the neutral showers of the default chain, and for
// simulation the truth (thrown particles, truth showers at the face, truth energy per block). kit/score/400_score.py
// reads it. Branch list: README.md.
//
// Parameters (-Phgb_ecal_dump:<NAME>=<value>):
//   OUTPUT     output ROOT file (default hgb_ecal_dump.root); one job, one input file
//   METHODS    comma-separated factory tags of DECALShower/DFCALShower; "default" is the empty tag (default "default")
//   REC_EMIN   hits below this energy in GeV are kept with flag bit 2 (default 0.010)
//   HIT_T_OFFSET_ECAL, HIT_T_OFFSET_FCAL  per block the pulse nearest bunch time + this is recorded, ns (20.0, 21.3)
//   TRUTH      -1: write truth when DMCThrown exists (default), 0: never
//   NEUTRAL    1: write the DNeutralShower list of the default chain and the track-match flag of default showers (default 1)
//   ALL_HITS   1: also write every factory hit (several per block when the readout has several pulses) with its
//              digitized pulse peak and integral, branches ah_* (hit-time study, Phase 2.5); default 0
//   BEAM       1: also write the tagged beam photons (DBeamPhoton: beam_E, beam_t, beam_sys 1 TAGH 2 TAGM 0 other,
//              beam_counter), the TOF points (DTOFPoint: tof_x, tof_y, tof_z, tof_t, tof_dE, tof_hbar, tof_vbar,
//              tof_hstat, tof_vstat) and the vote count of the RF bunch (bunch_votes), for the Compton selection of
//              the paper plots; default 0: no extra branch, no extra factory call, the record of before
//   TRACKS     1: also write the charged tracks (DChargedTrack), for the reference-physics selections: n_trk and per track
//              trk_q (charge of the best-FOM hypothesis), trk_best_pid (halld_recon Particle_t of the best-FOM
//              hypothesis: 14 proton, 8 pi+, 9 pi-, 11 K+, 2 e+, 3 e-), trk_has_p (1 when a proton hypothesis exists);
//              from the proton hypothesis when it exists, else the best-FOM one: trk_px, trk_py, trk_pz (GeV), trk_vx,
//              trk_vy, trk_vz (cm, at the point of closest approach to the beam line), trk_t (ns, at that point),
//              trk_pidfom (PID FOM of the hypothesis), trk_trkfom (FOM of its DTrackTimeBased), trk_ndf (its Ndof),
//              trk_dedx_cdc (DChargedTrackHypothesis::Get_dEdx_CDC_amp, the amplitude dE/dx that DTrackTimeBased::dEdx
//              uses, GeV/cm as stored), trk_dedx_fdc (DTrackTimeBased::ddEdx_FDC); the track at the calorimeter face
//              from the DTrackTimeBased extrapolations: trk_cx, trk_cy, trk_cz (cm) with trk_csys 1 = the ECAL entry
//              plane (used when its point lies inside the crystal array, DECALGeometry::isFiducial: the fit adds an
//              ECAL entry for every track crossing that plane, also those that go on into the glass), 2 = the FCAL
//              entry plane, 0 and -999 = none; default 0: no extra branch, no extra factory call, the record of before
#ifndef _JEventProcessor_hgb_ecal_dump_
#define _JEventProcessor_hgb_ecal_dump_

#include <JANA/JEventProcessor.h>
#include <JANA/Services/JLockService.h>

#include <memory>
#include <mutex>
#include <string>
#include <vector>

class TFile;
class TTree;

class JEventProcessor_hgb_ecal_dump : public JEventProcessor {
public:
    JEventProcessor_hgb_ecal_dump();
    ~JEventProcessor_hgb_ecal_dump() override;   // both defined in the .cc, where Record is complete
    void Init() override;
    void BeginRun(const std::shared_ptr<const JEvent>& event) override;
    void Process(const std::shared_ptr<const JEvent>& event) override;
    void Finish() override;

private:
    struct Record;   // branch buffers, defined in the .cc
    void Book();

    std::string OUTPUT = "hgb_ecal_dump.root";
    std::string METHODS = "default";
    double REC_EMIN = 0.010;
    double HIT_T_OFFSET_ECAL = 20.0, HIT_T_OFFSET_FCAL = 21.3;   // as ILRECO:HIT_T_OFFSET_*
    int TRUTH = -1;
    int NEUTRAL = 1;
    int ALL_HITS = 0;
    int BEAM = 0;
    int TRACKS = 0;

    std::vector<std::string> m_tags;   // factory tags, "" for default
    std::shared_ptr<JLockService> m_lock;
    std::mutex m_mutex;
    TFile* m_file = nullptr;
    TTree* m_tree = nullptr;
    std::unique_ptr<Record> m_rec;
    long m_entries = 0;
    std::vector<int> m_ecal_bad, m_fcal_bad;   // per block, of the current run
    int m_run = -1;
};

#endif
