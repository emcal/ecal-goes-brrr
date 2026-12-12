// Make the page "Training the networks" from the repository README (the part between the markers
// <!-- train:start --> and <!-- train:end -->), so the README and the site never disagree. Runs before every build.
import { readFileSync, writeFileSync } from 'node:fs';
import { fileURLToPath } from 'node:url';
import { dirname, join } from 'node:path';

const here = dirname(fileURLToPath(import.meta.url));
const readme = readFileSync(join(here, '..', '..', 'README.md'), 'utf8');
const m = readme.match(/<!-- train:start -->\n([\s\S]*?)<!-- train:end -->/);
if (!m) throw new Error('README.md has no train:start / train:end markers');
const front = `---
title: Training the networks
description: From simulated events to a trained network, its export for halld_recon, the score table and the comparison figures, step by step.
---

<!-- Made from README.md by scripts/train-page.mjs before every build: edit the README, not this file. -->

The kit is the folder \`kit/\` of the repository; every command below runs from the repository root.

`;
writeFileSync(join(here, '..', 'src', 'content', 'docs', 'train.md'), front + m[1]);
console.log('train.md written from README.md');
