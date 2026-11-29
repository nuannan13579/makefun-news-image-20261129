// Entry program for make.fun's "Sum up 29 November's world news in one image".
//
// The image is entry.png, drawn by draw_poster.py and committed beside this
// file: Spain's snap election of Sunday 29 November 2026, told through the
// final polls and the three seat counts that decide the night.
//
// The grader runs this program offline against a read-only copy of the
// repository and reads back exactly one file: entry.png inside the output
// directory (/output in the grader's container; MAKEFUN_OUTPUT_DIR stands
// in for it locally). This program's whole job is to deliver those bytes,
// but first it re-checks the file against the gate's published limits --
// a real PNG, no side over 1024 px, no more than 1 MiB -- so a broken
// image fails here with a clear message instead of silently scoring 0.
//
//   mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
//
// Node 22, standard library only.

import { mkdirSync, readFileSync, writeFileSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const LIMIT_BYTES = 1_048_576; // 1 MiB, per the competition rules
const LIMIT_SIDE = 1_024; // px, per the competition rules

const here = dirname(fileURLToPath(import.meta.url));
const bytes = readFileSync(join(here, "entry.png"));

// The eight-byte PNG signature; a file that does not start with it is not
// a PNG at all, whatever its name says.
const PNG_MAGIC = Buffer.from([0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a]);
if (!bytes.subarray(0, 8).equals(PNG_MAGIC)) {
  throw new Error("entry.png: missing PNG signature");
}

// IHDR is always the first chunk: its data opens with width and height as
// big-endian uint32s, which land at byte offsets 16 and 20 of the file.
const width = bytes.readUInt32BE(16);
const height = bytes.readUInt32BE(20);
if (width === 0 || height === 0 || width > LIMIT_SIDE || height > LIMIT_SIDE) {
  throw new Error(`entry.png: ${width}x${height} is outside the ${LIMIT_SIDE}px limit`);
}
if (bytes.length > LIMIT_BYTES) {
  throw new Error(`entry.png: ${bytes.length} bytes is over the 1 MiB limit`);
}

// Walk every chunk to the end of the file, verifying each one's CRC-32
// (over the chunk type and data) and requiring a closing IEND with no
// trailing bytes. The gate reads the image as a whole file; a truncated
// or corrupt chunk stream should fail here, not there.
const CRC_TABLE = (() => {
  const table = new Int32Array(256);
  for (let n = 0; n < 256; n++) {
    let c = n;
    for (let k = 0; k < 8; k++) c = c & 1 ? 0xedb88320 ^ (c >>> 1) : c >>> 1;
    table[n] = c;
  }
  return table;
})();
function crc32(buf: Buffer, start: number, end: number): number {
  let c = 0xffffffff;
  for (let i = start; i < end; i++) c = CRC_TABLE[(c ^ buf[i]) & 0xff] ^ (c >>> 8);
  return (c ^ 0xffffffff) >>> 0;
}
let offset = 8;
let sawIend = false;
while (offset < bytes.length) {
  if (offset + 12 > bytes.length) throw new Error("entry.png: truncated chunk");
  const length = bytes.readUInt32BE(offset);
  const type = bytes.toString("ascii", offset + 4, offset + 8);
  const dataEnd = offset + 8 + length;
  if (dataEnd + 4 > bytes.length) throw new Error(`entry.png: truncated ${type} chunk`);
  if (crc32(bytes, offset + 4, dataEnd) !== bytes.readUInt32BE(dataEnd)) {
    throw new Error(`entry.png: CRC mismatch in ${type} chunk`);
  }
  offset = dataEnd + 4;
  if (type === "IEND") {
    sawIend = true;
    break;
  }
}
if (!sawIend || offset !== bytes.length) {
  throw new Error("entry.png: no closing IEND chunk");
}

const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
mkdirSync(outDir, { recursive: true });
writeFileSync(join(outDir, "entry.png"), bytes);
console.log(`entry.png: ${width}x${height}, ${bytes.length} bytes -> ${join(outDir, "entry.png")}`);
