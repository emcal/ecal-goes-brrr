// @ts-check
import { defineConfig } from 'astro/config';
import starlight from '@astrojs/starlight';

// GitLab CI (.gitlab-ci.yml) sets SITE_URL and BASE_PATH from the Pages address of the project;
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
        'Attention networks that reconstruct photon showers in the GlueX forward calorimeter (lead-tungstate crystals and lead glass): training, export to halld_recon, comparison with the existing reconstruction.',
      logo: { src: './src/assets/logo-mark.svg', alt: 'ecal goes brrr' },
      favicon: '/favicon.svg',
      customCss: ['./src/styles/sroai.css', './src/styles/brrr.css'],
      sidebar: [
        { label: 'Home', slug: 'index' },
        { label: 'Training', slug: 'train' },
        {
          label: 'Methods',
          items: [
            { label: 'Networks', slug: 'networks' },
            { label: 'Network designs', slug: 'network-designs' },
            { label: 'Stitched network in detail', slug: 'how-the-network-works' },
            { label: 'ILRECO', slug: 'ilreco' },
            { label: 'Calorimeter objects', slug: 'calorimeter-objects' },
          ],
        },
        {
          label: 'Results (simulation)',
          items: [
            { label: 'Method comparison', slug: 'comparison' },
            { label: 'Retraining', slug: 'retraining' },
          ],
        },
        {
          label: 'Hall D internal (real data)',
          items: [
            { label: 'Block calibration', slug: 'internal/block-calibration' },
            { label: 'Energy corrections', slug: 'internal/energy-corrections' },
            { label: 'Calibration report, 9 December', slug: 'internal/calibration-report' },
            { label: 'Method comparison, real data', slug: 'internal/methods-compared' },
            { label: 'Extra π⁰ and η decays', slug: 'internal/extra-mesons' },
            { label: 'Simulation tuning', slug: 'internal/simulation-against-data' },
            { label: 'Fine-tuning on real Compton photons', slug: 'internal/phase13-wave-a' },
          ],
        },
      ],
      tableOfContents: { minHeadingLevel: 2, maxHeadingLevel: 3 },
      lastUpdated: false,
      pagination: true,
    }),
  ],
});
