// @ts-check
import { defineConfig } from 'astro/config';
import starlight from '@astrojs/starlight';

// GitHub Actions (.github/workflows/site.yml) sets SITE_URL and BASE_PATH from the Pages address of the repository;
// a local build serves from the root.
const base = process.env.BASE_PATH || '/';

export default defineConfig({
  site: process.env.SITE_URL,
  base,
  trailingSlash: 'always',
  // Renamed pages keep their old address working.
  redirects: {
    // The destination needs the base path written out: Astro does not add it to redirect targets.
    '/internal/calibration-pipeline/': `${base.replace(/\/$/, '')}/internal/calibration-automation/`,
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
            { label: '22-23 December 2026', slug: 'blog/2026-12-23' },
            { label: '20-21 December 2026', slug: 'blog/2026-12-21' },
          ],
        },
        {
          label: 'ILRECO',
          items: [
            { label: 'Profile-based island clustering', slug: 'ilreco' },
            { label: 'RF time', slug: 'internal/ilreco-timing' },
            { label: 'Joining and separation', slug: 'internal/ilreco-joining' },
            { label: 'Implementation', slug: 'internal/give-back-ilreco' },
          ],
        },
        { label: 'η skim', slug: 'internal/eta-skim' },
        {
          label: 'AI reconstruction',
          items: [
            { label: 'Networks', slug: 'networks' },
            { label: 'Network designs', slug: 'network-designs' },
            { label: 'Stitched network in detail', slug: 'how-the-network-works' },
            { label: 'Retraining', slug: 'retraining' },
            { label: 'Fine-tuning on real Compton photons', slug: 'internal/phase13-wave-a' },
          ],
        },
        {
          label: 'Method comparison',
          items: [
            { label: 'Simulation', slug: 'comparison' },
            { label: 'Real data', slug: 'internal/methods-compared' },
            { label: 'Real data, calibration of 24 December', slug: 'internal/ecal2-phase1' },
            { label: 'Extra π⁰ and η decays', slug: 'internal/extra-mesons' },
          ],
        },
        {
          label: 'Detector tuning',
          items: [
            { label: 'Calibration', slug: 'internal/calibration' },
            { label: 'Calibration explorer', slug: 'internal/calibration-explorer' },
            { label: 'Run groups of 2025-01', slug: 'internal/calib-wiki-groups' },
            { label: 'Calibration automation', slug: 'internal/calibration-automation' },
            { label: 'Give-back: files, CCDB, code', slug: 'internal/give-back' },
            { label: 'Crystal energy corrections (ECAL)', slug: 'internal/energy-ecal' },
            { label: 'Lead-glass energy corrections (FCAL)', slug: 'internal/energy-fcal' },
            { label: 'Low-energy Compton scattering', slug: 'internal/low-energy-compton' },
            { label: 'Default and Somov, 11 December', slug: 'internal/energy-corrections' },
            { label: 'Simulation tuning', slug: 'internal/simulation-against-data' },
            {
              label: 'Earlier reports',
              collapsed: true,
              items: [
                { label: 'Calibration, early report (10 December)', slug: 'internal/block-calibration' },
                { label: 'Calibration, first report (9 December)', slug: 'internal/calibration-report' },
              ],
            },
          ],
        },
        {
          label: 'Software',
          items: [
            { label: 'Calorimeter objects in halld_recon', slug: 'calorimeter-objects' },
            { label: 'Training networks', slug: 'train' },
            { label: 'Calibration', slug: 'internal/calibration-guide' },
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
