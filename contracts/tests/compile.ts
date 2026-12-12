import { execFileSync } from "node:child_process";
import { copyFileSync, mkdtempSync, rmSync } from "node:fs";
import { basename, join } from "node:path";

export async function withCompiledContracts(
  sources: string[],
  run: (outputDir: string) => Promise<void>,
): Promise<void> {
  const contractsDir = join(__dirname, "..");
  const tempDir = mkdtempSync(join(contractsDir, ".sandbox-"));
  try {
    for (const source of sources) {
      const name = basename(source);
      copyFileSync(join(contractsDir, source), join(tempDir, name));
      execFileSync(process.execPath, [
        join(contractsDir, "node_modules/@tact-lang/compiler/bin/tact.js"),
        "--quiet", "--output", "output", name,
      ], { cwd: tempDir });
    }
    await run(join(tempDir, "output"));
  } finally {
    rmSync(tempDir, { recursive: true, force: true });
  }
}
