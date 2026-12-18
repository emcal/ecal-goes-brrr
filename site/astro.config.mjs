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
            { label: 'About the blog', slug: 'blog' },
            { label: '17 December 2026', slug: 'blog/2026-12-17' },
            { label: '16 December 2026', slug: 'blog/2026-12-16' },
            { label: '15 December 2026', slug: 'blog/2026-12-15' },
          ],
        },
        { label: 'ILRECO: profile-based island clustering', slug: 'ilreco' },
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
            { label: 'Extra π⁰ and η decays', slug: 'internal/extra-mesons' },
          ],
        },
        {
          label: 'Detector tuning',
          items: [
            { label: 'Give-back: files, CCDB, code', slug: 'internal/give-back' },
            { label: 'Block calibration', slug: 'internal/block-calibration' },
            { label: 'Crystal energy corrections (ECAL)', slug: 'internal/energy-ecal' },
            { label: 'Lead-glass energy corrections (FCAL)', slug: 'internal/energy-fcal' },
            { label: 'Low-energy Compton scattering', slug: 'internal/low-energy-compton' },
            { label: 'Default and Somov, 11 December', slug: 'internal/energy-corrections' },
            { label: 'Simulation tuning', slug: 'internal/simulation-against-data' },
            { label: 'Prior calibration report', slug: 'internal/calibration-report' },
          ],
        },
        {
          label: 'Software',
          items: [
            { label: 'Calorimeter objects in halld_recon', slug: 'calorimeter-objects' },
            { label: 'Training networks', slug: 'train' },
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
