import assert from "node:assert/strict";
import { execFileSync } from "node:child_process";
import { copyFileSync, mkdtempSync, rmSync } from "node:fs";
import { join } from "node:path";
import { test } from "node:test";
import { toNano } from "@ton/core";
import { Blockchain } from "@ton/sandbox";

test("Miete erfordert positive Zellzahl, Laufzeit und ausreichenden Nachrichtenwert", async () => {
  const contractsDir = join(__dirname, "..");
  const tempDir = mkdtempSync(join(contractsDir, ".sandbox-"));
  try {
    copyFileSync(join(contractsDir, "vermietung.tact"), join(tempDir, "vermietung.tact"));
    execFileSync(process.execPath, [
      join(contractsDir, "node_modules/@tact-lang/compiler/bin/tact.js"),
      "--quiet", "--output", "output", "vermietung.tact",
    ], { cwd: tempDir });
    const { SaiVermietung } = await import(join(tempDir, "output/vermietung.tact_SaiVermietung.ts"));
    const blockchain = await Blockchain.create();
    const owner = await blockchain.treasury("owner");
    const renter = await blockchain.treasury("renter");
    const contract = blockchain.openContract(await SaiVermietung.fromInit(owner.address, 0n, toNano("1")));

    for (const [queryId, zellen, tage] of [[1n, 0n, 1n], [2n, 1n, 0n], [3n, 0n, 0n]]) {
      await contract.send(renter.getSender(), { value: toNano("5") },
        { $$type: "Miete", queryId, zellen, tage, modus: 0n });
      assert.equal(await contract.getGetVertrag(0n), null);
    }

    await contract.send(renter.getSender(), { value: toNano("3.99") },
      { $$type: "Miete", queryId: 4n, zellen: 2n, tage: 2n, modus: 0n });
    assert.equal(await contract.getGetVertrag(0n), null);

    await contract.send(renter.getSender(), { value: toNano("4.1") },
      { $$type: "Miete", queryId: 5n, zellen: 2n, tage: 2n, modus: 0n });
    const rental = await contract.getGetVertrag(0n);
    assert.equal(rental?.aktiv, true);
    assert.equal(rental?.zellen, 2n);
    assert.equal(rental?.tage, 2n);
  } finally {
    rmSync(tempDir, { recursive: true, force: true });
  }
});
