// Entry for "One Image: The Fridge at 3 A.M."
// Copies the pre-rendered entry.png (drawn by gen_image.py) to the
// output directory the grader reads: $MAKEFUN_OUTPUT_DIR or /output.
import { copyFileSync, mkdirSync, readFileSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const here = dirname(fileURLToPath(import.meta.url));
const src = join(here, "entry.png");

// Gate guard: the image must be a whole PNG of at most 1 MiB and
// 1024x1024. Fail loudly here rather than write an invalid entry.
const bytes = readFileSync(src);
const PNG_SIG = [0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a];
if (bytes.length > 1_048_576 || !PNG_SIG.every((b, i) => bytes[i] === b)) {
  throw new Error("entry.png is not a PNG within the 1 MiB gate");
}
const width = bytes.readUInt32BE(16);
const height = bytes.readUInt32BE(20);
if (width > 1024 || height > 1024) {
  throw new Error(`entry.png is ${width}x${height}, over the 1024x1024 gate`);
}

const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
mkdirSync(outDir, { recursive: true });
copyFileSync(src, join(outDir, "entry.png"));
