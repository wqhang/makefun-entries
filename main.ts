import { readdirSync, readFileSync, writeFileSync, mkdirSync } from "node:fs";

// Reverse scan: the first time a line is met from the end is its last
// occurrence, so unseen lines collected backwards, then reversed, are
// exactly the distinct lines in last-occurrence order. Lines compare
// as whole strings (byte-exact for valid UTF-8, BOM kept by readFileSync).
const name = readdirSync("/input").find((f) => f.endsWith(".in"))!;
const lines = readFileSync("/input/" + name, "utf8").split("\n");
lines.pop(); // trailing LF leaves one empty tail piece
const seen = new Set<string>();
const kept: string[] = [];
for (let i = lines.length - 1; i >= 0; i--) {
  const line = lines[i];
  if (!seen.has(line)) {
    seen.add(line);
    kept.push(line);
  }
}
kept.reverse();
mkdirSync("/output", { recursive: true });
const answer = kept.join("\n") + "\n";
writeFileSync("/output/" + name.replace(/\.in$/, ".out"), answer);
