const { spawnSync } = require("node:child_process");
const { readdirSync } = require("node:fs");
const { join } = require("node:path");

const compiler = join(__dirname, "node_modules", "@tact-lang", "compiler", "bin", "tact.js");
const contracts = readdirSync(__dirname).filter((name) => name.endsWith(".tact")).sort();

if (contracts.length === 0) {
  throw new Error("Keine Tact-Contracts gefunden");
}

let failures = 0;
for (const name of contracts) {
  const result = spawnSync(process.execPath, [compiler, "--check", join(__dirname, name)], {
    encoding: "utf8",
  });
  if (result.error) {
    throw result.error;
  }
  if (result.status !== 0) {
    failures++;
    console.error(`FEHLER: ${name}\n${result.stdout}${result.stderr}`);
  } else {
    console.log(`OK: ${name}`);
  }
}

if (failures) {
  console.error(`${failures} von ${contracts.length} Contracts konnten nicht geprüft werden.`);
  process.exitCode = 1;
}
