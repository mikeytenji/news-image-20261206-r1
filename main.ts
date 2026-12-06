import { readFileSync, writeFileSync, mkdirSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const here = dirname(fileURLToPath(import.meta.url));
const src = join(here, "entry.png");
const out = "/output/entry.png";
mkdirSync(dirname(out), { recursive: true });
const bytes = readFileSync(src);
writeFileSync(out, bytes);
