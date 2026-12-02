// news-image-20261203: a front page for 3 December 2026, drawn by draw.py
// with PIL and shipped as entry.png beside this file. This program copies
// that image to the grader's output directory. Node 22, standard library
// only, no network. The copy is byte-for-byte, so both grader runs write
// the same file.
//
// Outside the grader's container, MAKEFUN_OUTPUT_DIR stands in for /output:
//   mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { copyFileSync, mkdirSync, statSync } from 'node:fs';
import { join } from 'node:path';

const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';
mkdirSync(outDir, { recursive: true });

const src = new URL('./entry.png', import.meta.url);
const dst = join(outDir, 'entry.png');
copyFileSync(src, dst);

const { size } = statSync(dst);
if (size > 1048576) {
  throw new Error(`entry.png is ${size} bytes, over the 1 MiB gate cap`);
}
console.log(`wrote entry.png (${size} bytes)`);
