// package.json holds the version, because changesets writes it there. This copies it into the two
// Blood files that repeat it; with --check it only reports a mismatch.
import { readFileSync, writeFileSync } from "node:fs";

const root = new URL("../", import.meta.url);
const { version } = JSON.parse(readFileSync(new URL("package.json", root), "utf8"));
const places = [
  ["package.blood", /(\n\s*version: ")([^"]+)(")/],
  ["src/main.blood", /(pub const VERSION: str = ")([^"]+)(")/],
];

let wrong = 0;
for (const [file, pattern] of places) {
  const url = new URL(file, root);
  const text = readFileSync(url, "utf8");
  const found = text.match(pattern);
  if (!found) throw new Error(`${file} has no version line`);
  if (found[2] === version) continue;
  if (process.argv.includes("--check")) {
    console.error(`${file} says ${found[2]}, package.json says ${version}`);
    wrong = 1;
  } else {
    writeFileSync(url, text.replace(pattern, `$1${version}$3`));
    console.log(`${file}: ${found[2]} -> ${version}`);
  }
}
process.exit(wrong);
