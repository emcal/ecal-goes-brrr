/* ilreco (https://github.com/emcal/ilreco; its src/ilreco/ilreco.c copied in as ilreco_c.inc) compiled for PbWO4 crystals.
 * scripts/ecal/002_build_plugin.sh copies the library source into the build folder as ilreco_c.inc (not .c, so the
 * plugin build does not compile it a third time). The seed-threshold scaling is the compile-time CALOR_MATERIAL. */
#define CALOR_MATERIAL 1
#include "ilreco_c.inc"
