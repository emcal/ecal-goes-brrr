// @ts-check
import { defineConfig } from 'astro/config';
import starlight from '@astrojs/starlight';

// GitHub Actions (.github/workflows/site.yml) sets SITE_URL and BASE_PATH from the Pages address of the repository;
// a local build serves from the root.
const base = process.env.BASE_PATH || '/';
const root = base.replace(/\/$/, '');

export default defineConfig({
  site: process.env.SITE_URL,
  base,
  trailingSlash: 'always',
  // Renamed pages keep their old address working.
  redirects: {
    // The destination needs the base path written out: Astro does not add it to redirect targets.
    '/internal/calibration-pipeline/': `${root}/calibration-automation/`,
    // The internal/ section was removed on 26 December 2026: every page moved one level up.
    '/internal/block-calibration/': `${root}/block-calibration/`,
    '/internal/calib-wiki-groups/': `${root}/calib-wiki-groups/`,
    '/internal/calibration-automation/': `${root}/calibration-automation/`,
    '/internal/calibration-explorer/': `${root}/calibration-explorer/`,
    '/internal/calibration-guide/': `${root}/calibration-guide/`,
    '/internal/calibration-report/': `${root}/calibration-report/`,
    '/internal/calibration/': `${root}/calibration/`,
    '/internal/ecal2-phase1/': `${root}/ecal2-phase1/`,
    '/internal/energy-corrections/': `${root}/energy-corrections/`,
    '/internal/energy-ecal/': `${root}/energy-ecal/`,
    '/internal/energy-fcal/': `${root}/energy-fcal/`,
    '/internal/eta-skim/': `${root}/eta-skim/`,
    '/internal/extra-mesons/': `${root}/extra-mesons/`,
    '/internal/give-back-ilreco/': `${root}/give-back-ilreco/`,
    '/internal/give-back/': `${root}/give-back/`,
    '/internal/ilreco-joining/': `${root}/ilreco-joining/`,
    '/internal/ilreco-timing/': `${root}/ilreco-timing/`,
    '/internal/low-energy-compton/': `${root}/low-energy-compton/`,
    '/internal/methods-compared/': `${root}/methods-compared/`,
    '/internal/phase13-wave-a/': `${root}/phase13-wave-a/`,
    '/internal/simulation-against-data/': `${root}/simulation-against-data/`,
  },
  integrations: [
    starlight({
      title: 'ecal goes brrr',
      description:
        'Reconstruction of the GlueX forward calorimeter (ECAL), AI and classical, with its calibration and analysis: documented, reproducible and open to checking by the community.',
      logo: { src: './src/assets/logo-mark.svg', alt: 'ecal goes brrr' },
      favicon: '/favicon.svg',
      customCss: ['./src/styles/sroai.css', './src/styles/brrr.css'],
      components: { Banner: './src/components/InternalBanner.astro' },
      sidebar: [
        { label: 'Home', slug: 'index' },
        {
          label: 'Blog',
          items: [
            { label: 'All entries', slug: 'blog' },
            { label: '24-31 December 2026', slug: 'blog/2026-12-31' },
            { label: '22-23 December 2026', slug: 'blog/2026-12-23' },
            { label: '20-21 December 2026', slug: 'blog/2026-12-21' },
          ],
        },
        {
          label: 'ILRECO',
          items: [
            { label: 'Profile-based island clustering', slug: 'ilreco' },
            { label: 'RF time', slug: 'ilreco-timing' },
            { label: 'Joining and separation', slug: 'ilreco-joining' },
            { label: 'Implementation', slug: 'give-back-ilreco' },
          ],
        },
        { label: 'η skim', slug: 'eta-skim' },
        {
          label: 'AI reconstruction',
          items: [
            { label: 'Networks', slug: 'networks' },
            { label: 'Network designs', slug: 'network-designs' },
            { label: 'Stitched network in detail', slug: 'how-the-network-works' },
            { label: 'Retraining', slug: 'retraining' },
            { label: 'Fine-tuning on real Compton photons', slug: 'phase13-wave-a' },
          ],
        },
        {
          label: 'Method comparison',
          items: [
            { label: 'Simulation', slug: 'comparison' },
            { label: 'Real data', slug: 'methods-compared' },
            { label: 'Real data, calibration of 24 December', slug: 'ecal2-phase1' },
            { label: 'Extra π⁰ and η decays', slug: 'extra-mesons' },
          ],
        },
        {
          label: 'Detector tuning',
          items: [
            { label: 'Calibration', slug: 'calibration' },
            { label: 'Calibration explorer', slug: 'calibration-explorer' },
            { label: 'Run groups of 2025-01', slug: 'calib-wiki-groups' },
            { label: 'Calibration automation', slug: 'calibration-automation' },
            { label: 'Give-back: files, CCDB, code', slug: 'give-back' },
            { label: 'Crystal energy corrections (ECAL)', slug: 'energy-ecal' },
            { label: 'Lead-glass energy corrections (FCAL)', slug: 'energy-fcal' },
            { label: 'Low-energy Compton scattering', slug: 'low-energy-compton' },
            { label: 'Default and Somov, 11 December', slug: 'energy-corrections' },
            { label: 'Simulation tuning', slug: 'simulation-against-data' },
            {
              label: 'Earlier reports',
              collapsed: true,
              items: [
                { label: 'Calibration, early report (10 December)', slug: 'block-calibration' },
                { label: 'Calibration, first report (9 December)', slug: 'calibration-report' },
              ],
            },
          ],
        },
        {
          label: 'Simulation fix',
          items: [
            { label: 'Cards by test date', slug: 'simulation-fix' },
            { label: 'Framework', slug: 'simulation-fix/framework' },
            { label: 'Waves and phases', slug: 'simulation-fix/waves-and-phases' },
            { label: 'Initial', slug: 'simulation-fix/initial' },
            { label: 'After wave 1', slug: 'simulation-fix/after-wave-1' },
            { label: 'Cards', collapsed: true, items: [{ autogenerate: { directory: 'simulation-fix/cards' } }] },
          ],
        },
        {
          label: 'Software',
          items: [
            { label: 'Calorimeter objects in halld_recon', slug: 'calorimeter-objects' },
            { label: 'Training networks', slug: 'train' },
            { label: 'Calibration', slug: 'calibration-guide' },
            { label: 'About this site', slug: 'about' },
          ],
        },
      ],
      tableOfContents: { minHeadingLevel: 2, maxHeadingLevel: 3 },
      lastUpdated: false,
      pagination: true,
    }),
  ],
});
