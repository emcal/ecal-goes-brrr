/* ilreco compiled a second time for lead glass (CALOR_MATERIAL 2: seed threshold scaled 20 ln(1+E) against
 * 7 ln(1+E) for PbWO4). Its public functions get the prefix ilreco_lg_ so that both builds live in one plugin;
 * IlrecoGrid.cc declares them. The opaque types keep their names: both builds share the same layout. */
#define CALOR_MATERIAL 2
#define ilreco_config_create ilreco_lg_config_create
#define ilreco_config_destroy ilreco_lg_config_destroy
#define ilreco_config_load_ll_profiles ilreco_lg_config_load_ll_profiles
#define ilreco_config_set_method ilreco_lg_config_set_method
#define ilreco_config_set_split ilreco_lg_config_set_split
#define ilreco_config_set_split_threshold ilreco_lg_config_set_split_threshold
#define ilreco_config_set_cell_mask ilreco_lg_config_set_cell_mask
#define ilreco_config_set_zcal ilreco_lg_config_set_zcal
#define ilreco_config_set_seed_threshold ilreco_lg_config_set_seed_threshold
#define ilreco_config_set_hole_classification ilreco_lg_config_set_hole_classification
#define ilreco_workspace_create ilreco_lg_workspace_create
#define ilreco_workspace_destroy ilreco_lg_workspace_destroy
#define ilreco_reconstruct ilreco_lg_reconstruct
#include "ilreco_c.inc"
