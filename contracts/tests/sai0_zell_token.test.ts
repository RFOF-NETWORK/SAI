import assert from "node:assert/strict";
import { join } from "node:path";
import { test } from "node:test";
import { toNano } from "@ton/core";
import { Blockchain } from "@ton/sandbox";
import { withCompiledContracts } from "./compile";

test("ZELL-Wandlung benötigt Systemfreigabe und verarbeitet jede ID höchstens einmal", async () => {
  await withCompiledContracts(["sai0_zell_token.tact"], async (outputDir) => {
    const { Sai0ZellToken } = await import(join(outputDir, "sai0_zell_token.tact_Sai0ZellToken.ts"));
    const chain = await Blockchain.create();
    const admin = await chain.treasury("admin");
    const renter = await chain.treasury("renter");
    const outsider = await chain.treasury("outsider");
    const contract = chain.openContract(await Sai0ZellToken.fromInit(admin.address));

    await contract.send(outsider.getSender(), { value: toNano("0.1") },
      { $$type: "ZellWandlung", queryId: 1n, mieteAnteil: 80n, mieter: renter.address });
    assert.equal(await contract.getGetTotalSupply(), 0n);
    assert.equal(await contract.getGetGuthaben(renter.address), null);

    await contract.send(admin.getSender(), { value: toNano("0.1") },
      { $$type: "ZellErschaffen", queryId: 2n, vonSperrung: 2n });
    assert.equal(await contract.getGetGuthaben(admin.address), 18n);
    await contract.send(admin.getSender(), { value: toNano("0.1") },
      { $$type: "ZellErschaffen", queryId: 2n, vonSperrung: 2n });
    assert.equal(await contract.getGetGuthaben(admin.address), 18n);
    await contract.send(admin.getSender(), { value: toNano("0.1") },
      { $$type: "ZellWandlung", queryId: 1n, mieteAnteil: 80n, mieter: renter.address });
    assert.equal(await contract.getGetGuthaben(renter.address), 10n);
    assert.equal(await contract.getGetTotalSupply(), 28n);

    await contract.send(admin.getSender(), { value: toNano("0.1") },
      { $$type: "ZellWandlung", queryId: 1n, mieteAnteil: 160n, mieter: outsider.address });
    assert.equal(await contract.getGetGuthaben(outsider.address), null);
    assert.equal(await contract.getGetTotalSupply(), 28n);

    await contract.send(admin.getSender(), { value: toNano("0.1") },
      { $$type: "ZellWandlung", queryId: 3n, mieteAnteil: 7n, mieter: renter.address });
    assert.equal(await contract.getGetTotalSupply(), 28n);
    await contract.send(admin.getSender(), { value: toNano("0.1") },
      { $$type: "ZellWandlung", queryId: 3n, mieteAnteil: 8n, mieter: renter.address });
    assert.equal(await contract.getGetTotalSupply(), 28n);
    await contract.send(admin.getSender(), { value: toNano("0.1") },
      { $$type: "ZellWandlung", queryId: 6n, mieteAnteil: 1n, mieter: outsider.address });
    assert.equal(await contract.getGetTotalSupply(), 28n);
    await contract.send(admin.getSender(), { value: toNano("0.1") },
      { $$type: "ZellWandlung", queryId: 7n, mieteAnteil: 1n, mieter: renter.address });
    assert.equal(await contract.getGetGuthaben(renter.address), 11n);
    assert.equal(await contract.getGetTotalSupply(), 29n);

    const fullZell = 10n ** 44n;
    await contract.send(admin.getSender(), { value: toNano("0.1") },
      { $$type: "ZellWandlung", queryId: 4n, mieteAnteil: fullZell, mieter: renter.address });
    assert.equal(await contract.getGetGuthaben(renter.address), 11n + fullZell / 8n);
    assert.equal(await contract.getGetTotalSupply(), 29n + fullZell / 8n);

    await contract.send(admin.getSender(), { value: toNano("0.1") },
      { $$type: "ZellErschaffen", queryId: 5n, vonSperrung: (1n << 256n) - 1n });
    assert.equal(await contract.getGetTotalSupply(), 29n + fullZell / 8n);
    await contract.send(admin.getSender(), { value: toNano("0.1") },
      { $$type: "ZellErschaffen", queryId: 5n, vonSperrung: 1n });
    assert.equal(await contract.getGetTotalSupply(), 38n + fullZell / 8n);
  });
});
