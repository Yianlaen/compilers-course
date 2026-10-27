// Fallback for machines without the native Graphviz `dot` command.
import { createRequire } from "node:module";
import { readFileSync, writeFileSync } from "node:fs";
import { homedir } from "node:os";
import { join } from "node:path";

const toolRoot = process.env.COMPILERS_TOOLS || join(homedir(), ".cache", "compilers-course-tools");
const require = createRequire(join(toolRoot, "package.json"));
const { instance } = require("@viz-js/viz");
const viz = await instance();
for (const path of process.argv.slice(2)) {
  writeFileSync(path.replace(/\.dot$/, ".svg"), viz.renderString(readFileSync(path, "utf8"), { format: "svg" }));
}
