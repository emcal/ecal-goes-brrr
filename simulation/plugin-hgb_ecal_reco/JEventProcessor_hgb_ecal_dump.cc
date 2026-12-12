// hgb_ecal_dump: event record of the ecal loop (see the header for the parameters, README.md for the branches).

#include "JEventProcessor_hgb_ecal_dump.h"
#include "DShowerHitShares.h"

#include <JANA/JEvent.h>
#include <DANA/DEvent.h>
#include <particleType.h>

#include <ECAL/DECALCluster.h>
#include <ECAL/DECALDigiHit.h>
#include <FCAL/DFCALDigiHit.h>
#include <ECAL/DECALGeometry.h>
#include <ECAL/DECALHit.h>
#include <ECAL/DECALShower.h>
#include <ECAL/DECALTruthShower.h>
#include <FCAL/DFCALCluster.h>
#include <FCAL/DFCALGeometry.h>
#include <FCAL/DFCALHit.h>
#include <FCAL/DFCALShower.h>
#include <FCAL/DFCALTruthShower.h>
#include <PID/DDetectorMatches.h>
#include <PID/DEventRFBunch.h>
#include <PID/DNeutralShower.h>
#include <PID/DBeamPhoton.h>
#include <PID/DChargedTrack.h>
#include <TOF/DTOFPoint.h>
#include <TRACKING/DMCThrown.h>
#include <TRACKING/DTrackTimeBased.h>

#include <TFile.h>
#include <TNamed.h>
#include <TTree.h>

#include <algorithm>
#include <cmath>
#include <map>
#include <sstream>
#include <unordered_map>

namespace {
constexpr int kEcalSize = 40, kFcalSize = 59;
// hit_flag bits
constexpr int FLAG_BAD = 1;     // block flagged in /ECAL/bad_block or /FCAL/block_quality (kept, never dropped)
constexpr int FLAG_BELOW = 2;   // E < REC_EMIN
constexpr int FLAG_MULTI = 4;   // the factory gave several hits in this block; the one nearest the RF time is kept
constexpr int FLAG_EXACT = 8;   // ... and two of them are identical in E and t: the doubled ECAL hit of DEventWriterHDDM (F15)
constexpr int kBlockKeyDet = 10000;
int BlockKey(int det, int row, int col) { return det * kBlockKeyDet + row * 100 + col; }
}  // namespace

// Branch buffers: one std::vector per per-object quantity. Showers of all methods share one list; sh_method is the
// index of the method in METHODS. A link is one (shower, hit) pair with the energy the shower takes from the hit;
// lk_E = -1 means the method associates the hit without saying how much it takes (the collaboration's ECAL clusters).
struct JEventProcessor_hgb_ecal_dump::Record {
    UInt_t run = 0; ULong64_t event = 0; Float_t bunch_t = 0; Int_t bunch_ok = 0;
    std::vector<int> hit_det, hit_row, hit_col, hit_flag;
    std::vector<float> hit_E, hit_t, hit_x, hit_y;
    std::vector<int> sh_method, sh_det, sh_nblk, sh_border, sh_match;
    std::vector<float> sh_E, sh_x, sh_y, sh_z, sh_t, sh_sE, sh_sx, sh_sy, sh_st, sh_conf;
    std::vector<int> lk_sh, lk_hit; std::vector<float> lk_E;
    std::vector<int> neu_sys, neu_sh, neu_sh2;
    std::vector<float> neu_E, neu_x, neu_y, neu_z, neu_t;
    std::vector<int> thr_pdg, thr_id, thr_parent;
    std::vector<float> thr_E, thr_px, thr_py, thr_pz, thr_vx, thr_vy, thr_vz;
    std::vector<int> tsh_det, tsh_primary, tsh_track, tsh_itrack, tsh_type;
    std::vector<float> tsh_E, tsh_x, tsh_y, tsh_z, tsh_t;
    std::vector<int> thit_det, thit_row, thit_col;
    std::vector<float> thit_E, thit_t;
    std::vector<int> ah_det, ah_row, ah_col, ah_peak, ah_integral, ah_qf, ah_ped, ah_nped, ah_nint, ah_src;   // Phase 9 pulse lines: quality flag, pedestal sum and its samples, integral samples, data source (0 = window raw data)
    std::vector<float> ah_E, ah_t;
    Int_t bunch_votes = 0;   // BEAM=1 only
    std::vector<int> beam_sys, beam_counter;
    std::vector<float> beam_E, beam_t;
    std::vector<int> tof_hbar, tof_vbar, tof_hstat, tof_vstat;
    std::vector<float> tof_x, tof_y, tof_z, tof_t, tof_dE;
    Int_t n_trk = 0;   // TRACKS=1 only
    std::vector<int> trk_q, trk_best_pid, trk_has_p, trk_ndf, trk_csys;
    std::vector<float> trk_px, trk_py, trk_pz, trk_vx, trk_vy, trk_vz, trk_t, trk_pidfom, trk_trkfom, trk_dedx_cdc, trk_dedx_fdc;
    std::vector<float> trk_cx, trk_cy, trk_cz;
};

JEventProcessor_hgb_ecal_dump::JEventProcessor_hgb_ecal_dump() { SetTypeName("JEventProcessor_hgb_ecal_dump"); }
JEventProcessor_hgb_ecal_dump::~JEventProcessor_hgb_ecal_dump() = default;

void JEventProcessor_hgb_ecal_dump::Init() {
    auto app = GetApplication();
    m_lock = app->GetService<JLockService>();
    app->SetDefaultParameter("hgb_ecal_dump:OUTPUT", OUTPUT, "output ROOT file");
    app->SetDefaultParameter("hgb_ecal_dump:METHODS", METHODS, "comma-separated shower factory tags; 'default' = empty tag");
    app->SetDefaultParameter("hgb_ecal_dump:REC_EMIN", REC_EMIN, "hit flag bit 2 below this energy, GeV");
    app->SetDefaultParameter("hgb_ecal_dump:HIT_T_OFFSET_ECAL", HIT_T_OFFSET_ECAL, "crystal hit record: the pulse nearest bunch time + this per block, ns");
    app->SetDefaultParameter("hgb_ecal_dump:HIT_T_OFFSET_FCAL", HIT_T_OFFSET_FCAL, "glass hit record: the pulse nearest bunch time + this per block, ns");
    app->SetDefaultParameter("hgb_ecal_dump:TRUTH", TRUTH, "-1: truth when DMCThrown exists; 0: never");
    app->SetDefaultParameter("hgb_ecal_dump:NEUTRAL", NEUTRAL, "1: DNeutralShower list and track match of the default chain");
    app->SetDefaultParameter("hgb_ecal_dump:ALL_HITS", ALL_HITS, "1: every factory hit with pulse peak and integral (ah_*)");
    app->SetDefaultParameter("hgb_ecal_dump:BEAM", BEAM, "1: tagged beam photons (beam_*), TOF points (tof_*) and bunch_votes");
    app->SetDefaultParameter("hgb_ecal_dump:TRACKS", TRACKS, "1: charged tracks (n_trk, trk_*): charge, PID, momentum, vertex, FOMs, dE/dx, point at the calorimeter face");
    std::stringstream list(METHODS);
    for (std::string tag; std::getline(list, tag, ',');) m_tags.push_back(tag == "default" ? "" : tag);
    m_rec = std::make_unique<Record>();
    Book();
}

void JEventProcessor_hgb_ecal_dump::Book() {
    m_lock->RootWriteLock();
    m_file = TFile::Open(OUTPUT.c_str(), "RECREATE");
    if (!m_file || m_file->IsZombie()) { m_lock->RootUnLock(); throw JException("hgb_ecal_dump: cannot open " + OUTPUT); }
    m_file->SetCompressionSettings(106);   // ZLIB 6: uproot reads it without extra packages
    m_tree = new TTree("ecal", "ecal loop event record");
    Record& r = *m_rec;
    m_tree->Branch("run", &r.run, "run/i");
    m_tree->Branch("event", &r.event, "event/l");
    m_tree->Branch("bunch_t", &r.bunch_t, "bunch_t/F");
    m_tree->Branch("bunch_ok", &r.bunch_ok, "bunch_ok/I");
#define VB(name) m_tree->Branch(#name, &r.name)
    VB(hit_det); VB(hit_row); VB(hit_col); VB(hit_flag); VB(hit_E); VB(hit_t); VB(hit_x); VB(hit_y);
    VB(sh_method); VB(sh_det); VB(sh_E); VB(sh_x); VB(sh_y); VB(sh_z); VB(sh_t); VB(sh_sE); VB(sh_sx); VB(sh_sy);
    VB(sh_st); VB(sh_nblk); VB(sh_border); VB(sh_match); VB(sh_conf);
    VB(lk_sh); VB(lk_hit); VB(lk_E);
    VB(neu_sys); VB(neu_sh); VB(neu_sh2); VB(neu_E); VB(neu_x); VB(neu_y); VB(neu_z); VB(neu_t);
    VB(thr_pdg); VB(thr_id); VB(thr_parent); VB(thr_E); VB(thr_px); VB(thr_py); VB(thr_pz); VB(thr_vx); VB(thr_vy); VB(thr_vz);
    VB(tsh_det); VB(tsh_primary); VB(tsh_track); VB(tsh_itrack); VB(tsh_type); VB(tsh_E); VB(tsh_x); VB(tsh_y); VB(tsh_z); VB(tsh_t);
    VB(thit_det); VB(thit_row); VB(thit_col); VB(thit_E); VB(thit_t);
    if (ALL_HITS) { VB(ah_det); VB(ah_row); VB(ah_col); VB(ah_E); VB(ah_t); VB(ah_peak); VB(ah_integral); VB(ah_qf); VB(ah_ped); VB(ah_nped); VB(ah_nint); VB(ah_src); }
    if (BEAM) {
        m_tree->Branch("bunch_votes", &r.bunch_votes, "bunch_votes/I");
        VB(beam_E); VB(beam_t); VB(beam_sys); VB(beam_counter);
        VB(tof_x); VB(tof_y); VB(tof_z); VB(tof_t); VB(tof_dE); VB(tof_hbar); VB(tof_vbar); VB(tof_hstat); VB(tof_vstat);
    }
    if (TRACKS) {
        m_tree->Branch("n_trk", &r.n_trk, "n_trk/I");
        VB(trk_q); VB(trk_best_pid); VB(trk_has_p); VB(trk_px); VB(trk_py); VB(trk_pz); VB(trk_vx); VB(trk_vy); VB(trk_vz);
        VB(trk_t); VB(trk_pidfom); VB(trk_trkfom); VB(trk_ndf); VB(trk_dedx_cdc); VB(trk_dedx_fdc);
        VB(trk_cx); VB(trk_cy); VB(trk_cz); VB(trk_csys);
    }
#undef VB
    std::ostringstream cfg;
    cfg << "ALL_HITS=" << ALL_HITS << "\nMETHODS=" << METHODS << "\nREC_EMIN=" << REC_EMIN << "\nTRUTH=" << TRUTH << "\nNEUTRAL=" << NEUTRAL << "\nformat=hgb_ecal_dump v1\n";
    if (BEAM) cfg << "BEAM=1\n";   // only when on: the config of a BEAM=0 record stays the one of before
    if (TRACKS) cfg << "TRACKS=1\n";   // likewise
    cfg << "HIT_T_OFFSET_ECAL=" << HIT_T_OFFSET_ECAL << "\nHIT_T_OFFSET_FCAL=" << HIT_T_OFFSET_FCAL << "\n";   // pulse choice
    TNamed("hgb_ecal_dump_config", cfg.str().c_str()).Write();
    m_lock->RootUnLock();
}

void JEventProcessor_hgb_ecal_dump::BeginRun(const std::shared_ptr<const JEvent>& event) {
    std::lock_guard<std::mutex> guard(m_mutex);
    if (event->GetRunNumber() == m_run) return;
    m_run = event->GetRunNumber();
    m_ecal_bad.assign(kEcalSize * kEcalSize, 0);
    m_fcal_bad.assign(kFcalSize * kFcalSize, 0);
    std::vector<double> ecal_bad;
    if (!DEvent::GetCalib(event, "/ECAL/bad_block", ecal_bad) && ecal_bad.size() == m_ecal_bad.size())
        for (size_t ch = 0; ch < ecal_bad.size(); ++ch) m_ecal_bad[ch] = ecal_bad[ch] > 0.5;   // ch = row*40 + column
    std::vector<double> fcal_quality;
    std::vector<const DFCALGeometry*> fgeom;
    event->Get(fgeom);
    if (!DEvent::GetCalib(event, "/FCAL/block_quality", fcal_quality) && !fgeom.empty())
        for (size_t ch = 0; ch < fcal_quality.size() && ch < (size_t)DFCALGeometry::kMaxChannels; ++ch) {
            if (!fgeom[0]->isBlockActive((int)ch)) continue;
            int q = (int)std::lround(fcal_quality[ch]);   // GOOD=0, BAD=1, NOISY=2
            if (q == 1 || q == 2) m_fcal_bad[fgeom[0]->row((int)ch) * kFcalSize + fgeom[0]->column((int)ch)] = 1;
        }
}

void JEventProcessor_hgb_ecal_dump::Process(const std::shared_ptr<const JEvent>& event) {
    Record r;
    r.run = event->GetRunNumber();
    r.event = event->GetEventNumber();

    // RF bunch of the event: the reference time of the hit record
    std::vector<const DEventRFBunch*> bunch;
    try { event->Get(bunch); } catch (...) {}
    if (!bunch.empty() && bunch[0]->dTimeSource != SYS_NULL) { r.bunch_t = bunch[0]->dTime; r.bunch_ok = 1; }

    // ---- BEAM=1: tagged beam photons, TOF points, RF bunch votes (Compton selection of the paper plots) --------------
    if (BEAM) {
        if (!bunch.empty()) r.bunch_votes = (Int_t)bunch[0]->dNumParticleVotes;
        std::vector<const DBeamPhoton*> beams;
        try { event->Get(beams); } catch (...) {}
        for (auto b : beams) {
            r.beam_E.push_back(b->energy()); r.beam_t.push_back(b->time());
            r.beam_sys.push_back(b->dSystem == SYS_TAGH ? 1 : b->dSystem == SYS_TAGM ? 2 : 0); r.beam_counter.push_back((int)b->dCounter);
        }
        std::vector<const DTOFPoint*> tofs;
        try { event->Get(tofs); } catch (...) {}
        for (auto p : tofs) {
            r.tof_x.push_back(p->pos.X()); r.tof_y.push_back(p->pos.Y()); r.tof_z.push_back(p->pos.Z()); r.tof_t.push_back(p->t); r.tof_dE.push_back(p->dE);
            r.tof_hbar.push_back(p->dHorizontalBar); r.tof_vbar.push_back(p->dVerticalBar);
            r.tof_hstat.push_back(p->dHorizontalBarStatus); r.tof_vstat.push_back(p->dVerticalBarStatus);
        }
    }

    const DECALGeometry* egeom = nullptr;
    const DFCALGeometry* fgeom = nullptr;
    { std::vector<const DECALGeometry*> g; event->Get(g); if (!g.empty()) egeom = g[0]; }
    { std::vector<const DFCALGeometry*> g; event->Get(g); if (!g.empty()) fgeom = g[0]; }

    // ---- hit record: one entry per block, the hit nearest the RF time + flight offset among those above REC_EMIN ---
    struct Cand { int det, row, col; float E, t; };
    std::vector<Cand> cands;
    std::vector<const DECALHit*> ehits;
    std::vector<const DFCALHit*> fhits;
    event->Get(ehits);
    event->Get(fhits);
    for (auto h : ehits) cands.push_back({1, h->row, h->column, h->E, h->t});
    for (auto h : fhits) cands.push_back({2, h->row, h->column, h->E, h->t});
    if (ALL_HITS) {   // every factory hit, with the pulse it came from (-1 when no digitized hit is associated)
        for (auto h : ehits) {
            auto dg = h->GetSingle<DECALDigiHit>();
            r.ah_det.push_back(1); r.ah_row.push_back(h->row); r.ah_col.push_back(h->column); r.ah_E.push_back(h->E); r.ah_t.push_back(h->t);
            r.ah_peak.push_back(dg ? (int)dg->pulse_peak : -1); r.ah_integral.push_back(dg ? (int)dg->pulse_integral : -1);
            r.ah_qf.push_back(dg ? (int)dg->QF : -1); r.ah_ped.push_back(dg ? (int)dg->pedestal : -1); r.ah_nped.push_back(dg ? (int)dg->nsamples_pedestal : -1);
            r.ah_nint.push_back(dg ? (int)dg->nsamples_integral : -1); r.ah_src.push_back(dg ? (int)dg->datasource : -1);
        }
        for (auto h : fhits) {
            auto dg = h->GetSingle<DFCALDigiHit>();
            r.ah_det.push_back(2); r.ah_row.push_back(h->row); r.ah_col.push_back(h->column); r.ah_E.push_back(h->E); r.ah_t.push_back(h->t);
            r.ah_peak.push_back(dg ? (int)dg->pulse_peak : -1); r.ah_integral.push_back(dg ? (int)dg->pulse_integral : -1);
            r.ah_qf.push_back(dg ? (int)dg->QF : -1); r.ah_ped.push_back(dg ? (int)dg->pedestal : -1); r.ah_nped.push_back(dg ? (int)dg->nsamples_pedestal : -1);
            r.ah_nint.push_back(dg ? (int)dg->nsamples_integral : -1); r.ah_src.push_back(dg ? (int)dg->datasource : -1);
        }
    }
    std::map<int, std::vector<int>> blocks;   // ordered by key: the record order does not depend on the factory's hit order
    for (int i = 0; i < (int)cands.size(); ++i) blocks[BlockKey(cands[i].det, cands[i].row, cands[i].col)].push_back(i);
    std::unordered_map<int, int> record_of_block;
    for (auto& [key, members] : blocks) {
        bool any_above = false;
        for (int i : members) any_above |= cands[i].E >= REC_EMIN;
        int best = -1;
        double best_dt = 1e30;
        for (int i : members) {
            if (any_above && cands[i].E < REC_EMIN) continue;
            const double expect = r.bunch_t + (cands[i].det == 1 ? HIT_T_OFFSET_ECAL : HIT_T_OFFSET_FCAL);
            double dt = r.bunch_ok ? std::fabs(cands[i].t - expect) : 0.0;
            bool better = best < 0 || dt < best_dt || (dt == best_dt && cands[i].E > cands[best].E);
            if (better) { best = i; best_dt = dt; }
        }
        const Cand& c = cands[best];
        bool exact = false;
        for (size_t i = 0; i < members.size(); ++i)
            for (size_t j = i + 1; j < members.size(); ++j)
                exact |= cands[members[i]].E == cands[members[j]].E && cands[members[i]].t == cands[members[j]].t;
        int flag = (c.E < REC_EMIN ? FLAG_BELOW : 0) | (members.size() > 1 ? FLAG_MULTI : 0) | (exact ? FLAG_EXACT : 0);
        float x = -999, y = -999;
        if (c.det == 1) {
            if (m_ecal_bad.size() && c.row >= 0 && c.row < kEcalSize && c.col >= 0 && c.col < kEcalSize && m_ecal_bad[c.row * kEcalSize + c.col]) flag |= FLAG_BAD;
            if (egeom) { DVector2 p = egeom->positionOnFace(c.row, c.col); x = p.X(); y = p.Y(); }
        } else {
            if (m_fcal_bad.size() && c.row >= 0 && c.row < kFcalSize && c.col >= 0 && c.col < kFcalSize && m_fcal_bad[c.row * kFcalSize + c.col]) flag |= FLAG_BAD;
            if (fgeom) { DVector2 p = fgeom->positionOnFace(c.row, c.col); x = p.X(); y = p.Y(); }
        }
        record_of_block[key] = r.hit_det.size();
        r.hit_det.push_back(c.det); r.hit_row.push_back(c.row); r.hit_col.push_back(c.col); r.hit_flag.push_back(flag);
        r.hit_E.push_back(c.E); r.hit_t.push_back(c.t); r.hit_x.push_back(x); r.hit_y.push_back(y);
    }
    auto link = [&](int shower, int det, int row, int col, float energy) {
        auto it = record_of_block.find(BlockKey(det, row, col));
        r.lk_sh.push_back(shower); r.lk_hit.push_back(it == record_of_block.end() ? -1 : it->second); r.lk_E.push_back(energy);
    };

    // ---- showers of every method, with their links to the hit record -----------------------------------------------
    const DDetectorMatches* matches = nullptr;
    if (NEUTRAL) { std::vector<const DDetectorMatches*> m; try { event->Get(m); } catch (...) {} if (!m.empty()) matches = m[0]; }
    std::unordered_map<const JObject*, int> default_index;   // shower object -> index, default chain, for the neutral list
    auto sigma = [](const TMatrixFSym& m, int i) -> float { return (m.GetNrows() > i && m(i, i) > 0) ? std::sqrt(m(i, i)) : 0.0f; };
    for (int method_i = 0; method_i < (int)m_tags.size(); ++method_i) {
        const std::string& tag = m_tags[method_i];
        std::vector<const DECALShower*> esh;
        std::vector<const DFCALShower*> fsh;
        event->Get(esh, tag);
        event->Get(fsh, tag);
        auto common = [&](const JObject* obj, int det, const TMatrixFSym& cov, int match) -> int {
            int idx = r.sh_E.size();
            if (tag.empty()) default_index[obj] = idx;
            r.sh_method.push_back(method_i); r.sh_det.push_back(det); r.sh_match.push_back(match);
            r.sh_sE.push_back(sigma(cov, 0)); r.sh_sx.push_back(sigma(cov, 1)); r.sh_sy.push_back(sigma(cov, 2)); r.sh_st.push_back(sigma(cov, 4));
            return idx;
        };
        auto shares_of = [](const JObject* obj) -> const hgb::DShowerHitShares* {
            std::vector<const hgb::DShowerHitShares*> s; obj->Get(s); return s.empty() ? nullptr : s[0];
        };
        for (auto s : esh) {
            int match = (matches && tag.empty()) ? (int)matches->Get_IsMatchedToTrack(s) : -1;
            int idx = common(s, 1, s->ExyztCovariance, match);
            r.sh_E.push_back(s->E); r.sh_x.push_back(s->pos.X()); r.sh_y.push_back(s->pos.Y()); r.sh_z.push_back(s->pos.Z());
            r.sh_t.push_back(s->t); r.sh_nblk.push_back(s->nBlocks); r.sh_border.push_back(s->isNearBorder);
            if (auto sh = shares_of(s)) {
                r.sh_conf.push_back(sh->confidence);
                for (auto& e : sh->entries) link(idx, e.detector, e.row, e.column, e.energy);
            } else {
                r.sh_conf.push_back(-1);
                std::vector<const DECALCluster*> clusters; s->Get(clusters);
                for (auto c : clusters) { std::vector<const DECALHit*> hits; c->Get(hits); for (auto h : hits) link(idx, 1, h->row, h->column, -1); }
            }
        }
        for (auto s : fsh) {
            int match = (matches && tag.empty()) ? (int)matches->Get_IsMatchedToTrack(s) : -1;
            int idx = common(s, 2, s->ExyztCovariance, match);
            DVector3 p = s->getPosition();
            r.sh_E.push_back(s->getEnergy()); r.sh_x.push_back(p.X()); r.sh_y.push_back(p.Y()); r.sh_z.push_back(p.Z());
            r.sh_t.push_back(s->getTime()); r.sh_nblk.push_back(s->getNumBlocks()); r.sh_border.push_back(s->getIsNearBorder());
            if (auto sh = shares_of(s)) {
                r.sh_conf.push_back(sh->confidence);
                for (auto& e : sh->entries) link(idx, e.detector, e.row, e.column, e.energy);
            } else {
                r.sh_conf.push_back(-1);
                std::vector<const DFCALCluster*> clusters; s->Get(clusters);
                for (auto c : clusters)
                    for (auto& h : c->GetHits())   // E = the part of the block's energy the cluster owns
                        if (fgeom) link(idx, 2, fgeom->row(h.ch), fgeom->column(h.ch), h.E);
            }
        }
    }

    // Links in a fixed order (shower, then hit record index): the clusters return their associated hits in
    // memory-address order, which differs between two runs of the same input.
    {
        std::vector<size_t> order(r.lk_sh.size());
        for (size_t i = 0; i < order.size(); ++i) order[i] = i;
        std::stable_sort(order.begin(), order.end(), [&](size_t a, size_t b) {
            return r.lk_sh[a] != r.lk_sh[b] ? r.lk_sh[a] < r.lk_sh[b] : r.lk_hit[a] < r.lk_hit[b];
        });
        std::vector<int> sh(order.size()), hit(order.size()); std::vector<float> energy(order.size());
        for (size_t i = 0; i < order.size(); ++i) { sh[i] = r.lk_sh[order[i]]; hit[i] = r.lk_hit[order[i]]; energy[i] = r.lk_E[order[i]]; }
        r.lk_sh.swap(sh); r.lk_hit.swap(hit); r.lk_E.swap(energy);
    }

    // ---- neutral showers of the default chain (track-unmatched; ECAL and FCAL showers merged near the boundary) -----
    if (NEUTRAL) {
        std::vector<const DNeutralShower*> neutrals;
        try { event->Get(neutrals); } catch (...) {}
        for (auto n : neutrals) {
            if (n->dDetectorSystem == SYS_BCAL) continue;
            auto it = default_index.find(n->dBCALFCALShower);
            int second = -1;   // the ECAL shower merged into an FCAL-based neutral shower (dDetectorSystem SYS_ECAL_FCAL)
            std::vector<const DECALShower*> merged; n->Get(merged);
            // associated objects come back in memory-address order: take the lowest shower index so reruns agree
            for (auto e : merged) {
                auto jt = default_index.find(e);
                if (jt != default_index.end() && e != n->dBCALFCALShower && (second < 0 || jt->second < second)) second = jt->second;
            }
            r.neu_sys.push_back((int)n->dDetectorSystem); r.neu_sh.push_back(it == default_index.end() ? -1 : it->second); r.neu_sh2.push_back(second);
            r.neu_E.push_back(n->dEnergy); r.neu_x.push_back(n->dSpacetimeVertex.X()); r.neu_y.push_back(n->dSpacetimeVertex.Y());
            r.neu_z.push_back(n->dSpacetimeVertex.Z()); r.neu_t.push_back(n->dSpacetimeVertex.T());
        }
    }

    // ---- truth (simulation) ------------------------------------------------------------------------------------------
    if (TRUTH != 0) {
        std::vector<const DMCThrown*> thrown;
        try { event->Get(thrown); } catch (...) {}
        if (!thrown.empty()) {
            for (auto p : thrown) {
                r.thr_pdg.push_back(p->pdgtype ? p->pdgtype : PDGtype(p->PID())); r.thr_id.push_back(p->myid); r.thr_parent.push_back(p->parentid);
                r.thr_E.push_back(p->energy()); r.thr_px.push_back(p->momentum().X()); r.thr_py.push_back(p->momentum().Y()); r.thr_pz.push_back(p->momentum().Z());
                r.thr_vx.push_back(p->position().X()); r.thr_vy.push_back(p->position().Y()); r.thr_vz.push_back(p->position().Z());
            }
            std::vector<const DECALTruthShower*> ets; std::vector<const DFCALTruthShower*> fts;
            try { event->Get(ets); } catch (...) {}
            try { event->Get(fts); } catch (...) {}
            auto add_truth_shower = [&](int det, auto s) {
                r.tsh_det.push_back(det); r.tsh_primary.push_back(s->primary()); r.tsh_track.push_back(s->track()); r.tsh_itrack.push_back(s->itrack());
                r.tsh_type.push_back(s->type()); r.tsh_E.push_back(s->E()); r.tsh_x.push_back(s->x()); r.tsh_y.push_back(s->y());
                r.tsh_z.push_back(s->z()); r.tsh_t.push_back(s->t());
            };
            for (auto s : ets) add_truth_shower(1, s);
            for (auto s : fts) add_truth_shower(2, s);
            std::vector<const DECALHit*> eth; std::vector<const DFCALHit*> fth;
            try { event->Get(eth, "TRUTH"); } catch (...) {}
            try { event->Get(fth, "TRUTH"); } catch (...) {}
            for (auto h : eth) { r.thit_det.push_back(1); r.thit_row.push_back(h->row); r.thit_col.push_back(h->column); r.thit_E.push_back(h->E); r.thit_t.push_back(h->t); }
            for (auto h : fth) { r.thit_det.push_back(2); r.thit_row.push_back(h->row); r.thit_col.push_back(h->column); r.thit_E.push_back(h->E); r.thit_t.push_back(h->t); }
        }
    }

    // ---- TRACKS=1: charged tracks, after every other factory call so the calls of a TRACKS=0 record keep their order -
    if (TRACKS) {
        std::vector<const DChargedTrack*> tracks;
        try { event->Get(tracks); } catch (...) {}
        auto face = [&](const DTrackTimeBased* ttb, DetectorSystem_t sys) -> const DTrackFitter::Extrapolation_t* {
            if (!ttb) return nullptr;
            auto it = ttb->extrapolations.find(sys);
            return (it == ttb->extrapolations.end() || it->second.empty()) ? nullptr : &it->second[0];   // [0]: entry plane
        };
        for (auto trk : tracks) {
            const DChargedTrackHypothesis* best = trk->Get_BestFOM();
            if (!best) continue;
            const DChargedTrackHypothesis* proton = trk->Get_Hypothesis(Proton);
            const DChargedTrackHypothesis* h = proton ? proton : best;
            const DTrackTimeBased* ttb = h->Get_TrackTimeBased();
            r.trk_q.push_back(trk->Get_Charge()); r.trk_best_pid.push_back((int)best->PID()); r.trk_has_p.push_back(proton ? 1 : 0);
            DVector3 p = h->momentum(), v = h->position();
            r.trk_px.push_back(p.X()); r.trk_py.push_back(p.Y()); r.trk_pz.push_back(p.Z());
            r.trk_vx.push_back(v.X()); r.trk_vy.push_back(v.Y()); r.trk_vz.push_back(v.Z()); r.trk_t.push_back(h->time());
            r.trk_pidfom.push_back(h->Get_FOM()); r.trk_trkfom.push_back(ttb ? ttb->FOM : -999); r.trk_ndf.push_back(ttb ? ttb->Ndof : -1);
            r.trk_dedx_cdc.push_back(h->Get_dEdx_CDC_amp()); r.trk_dedx_fdc.push_back(ttb ? ttb->ddEdx_FDC : -999);
            const DTrackFitter::Extrapolation_t* ex = face(ttb, SYS_ECAL);
            int csys = 1;
            if (ex && !(egeom && egeom->isFiducial(ex->position.X(), ex->position.Y()))) ex = nullptr;
            if (!ex) { ex = face(ttb, SYS_FCAL); csys = 2; }
            if (!ex) csys = 0;
            r.trk_cx.push_back(ex ? ex->position.X() : -999); r.trk_cy.push_back(ex ? ex->position.Y() : -999);
            r.trk_cz.push_back(ex ? ex->position.Z() : -999); r.trk_csys.push_back(csys);
        }
        r.n_trk = (Int_t)r.trk_q.size();
    }

    // ---- write: the branches point at m_rec, so the event's record is moved there under the ROOT lock ---------------
    std::lock_guard<std::mutex> guard(m_mutex);
    m_lock->RootWriteLock();
    *m_rec = std::move(r);
    m_tree->Fill();
    m_entries++;
    m_lock->RootUnLock();
}

void JEventProcessor_hgb_ecal_dump::Finish() {
    std::lock_guard<std::mutex> guard(m_mutex);
    m_lock->RootWriteLock();
    if (m_file) {
        m_file->cd();
        m_tree->Write();
        m_file->Close();
        delete m_file;
        m_file = nullptr;
    }
    m_lock->RootUnLock();
    jout << "hgb_ecal_dump: wrote " << m_entries << " events to " << OUTPUT << jendl;
}
