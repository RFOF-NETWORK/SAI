import assert from "node:assert/strict";
import { join } from "node:path";
import { test } from "node:test";
import { toNano } from "@ton/core";
import { Blockchain } from "@ton/sandbox";
import { withCompiledContracts } from "./compile";

test("Miete prüft Eingaben und Kündigungsberechtigung", async () => {
  await withCompiledContracts(["vermietung.tact"], async (outputDir) => {
    const { SaiVermietung } = await import(join(outputDir, "vermietung.tact_SaiVermietung.ts"));
    const blockchain = await Blockchain.create();
    const owner = await blockchain.treasury("owner");
    const renter = await blockchain.treasury("renter");
    const outsider = await blockchain.treasury("outsider");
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

    await contract.send(outsider.getSender(), { value: toNano("0.1") },
      { $$type: "Mietende", queryId: 6n, mietId: 0n });
    assert.equal((await contract.getGetVertrag(0n))?.aktiv, true);

    await contract.send(renter.getSender(), { value: toNano("0.1") },
      { $$type: "Mietende", queryId: 7n, mietId: 0n });
    assert.equal((await contract.getGetVertrag(0n))?.aktiv, false);

    await contract.send(renter.getSender(), { value: toNano("2") },
      { $$type: "Miete", queryId: 8n, zellen: 1n, tage: 1n, modus: 3n });
    assert.equal(await contract.getGetVertrag(1n), null);
  });
});
