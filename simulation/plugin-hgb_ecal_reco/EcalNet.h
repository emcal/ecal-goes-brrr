// EcalNet: the forward pass of the ecal loop's network (kit/nets/310_ecal_net.py) in plain C++.
//
// No inference library: the network is small (three pre-norm transformer encoder layers of width 64 over the hits of
// one event, and a share head over 49 candidate cells), and a loop in double precision gives the same shares on every
// machine (ecal-loop.md, The network inside a factory: one thread, identical output for identical input). The weights
// come from kit/export/313_export_weights.py. 314_check_ai_factory.py compares this code with PyTorch.
#ifndef _EcalNet_h_
#define _EcalNet_h_

#include <map>
#include <string>
#include <vector>

namespace hgb {

class EcalNet {
public:
    static constexpr int kCandidates = 49;   // 7 x 7 cells of the hit's own detector, row-major from (-3, -3)
    static constexpr int kColumns = 51;      // the candidates, then "no shower", then "centre outside"

    explicit EcalNet(const std::string& weights_file);

    struct Input {
        std::vector<std::vector<float>> features;        // per hit: x/100, y/100, ln E, is crystal, is glass, pitch/4
        std::vector<std::vector<unsigned char>> exists;  // per hit, per candidate: a real cell
        std::vector<std::vector<int>> occupant;          // per hit, per candidate: index of the hit in that cell, -1 none
    };
    // per hit, the shares over the 51 columns (non-existent candidates get exactly 0)
    std::vector<std::vector<double>> Shares(const Input& in) const;

private:
    using Matrix = std::vector<double>;   // row-major
    const std::vector<float>& W(const std::string& name) const;
    void Linear(const std::string& prefix, const Matrix& x, int n, int d_in, int d_out, Matrix& y) const;
    void LayerNorm(const std::string& prefix, Matrix& x, int n, int d) const;

    int m_d_model = 0, m_layers = 0, m_heads = 0, m_d_ff = 0;
    bool m_looped = false;   // one layer (encoder.layers.0) applied m_layers times (looped network)
    std::map<std::string, std::vector<float>> m_weights;
};

}  // namespace hgb

#endif
