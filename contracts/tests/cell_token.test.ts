import assert from "node:assert/strict";
import { join } from "node:path";
import { test } from "node:test";
import { beginCell, toNano } from "@ton/core";
import { Blockchain, createShardAccount } from "@ton/sandbox";
import { withCompiledContracts } from "./compile";

test("CELL-Mint und Transfer prüfen Berechtigungen und korrigieren Bounces", async () => {
  await withCompiledContracts(["cell_token.tact", "tests/reject.tact"], async (outputDir) => {
    const { CellMaster } = await import(join(outputDir, "cell_token.tact_CellMaster.ts"));
    const { CellWallet } = await import(join(outputDir, "cell_token.tact_CellWallet.ts"));
    const { RejectCellTransfer } = await import(join(outputDir, "reject.tact_RejectCellTransfer.ts"));
    const chain = await Blockchain.create();
    const admin = await chain.treasury("admin");
    const owner = await chain.treasury("owner");
    const recipient = await chain.treasury("recipient");
    const outsider = await chain.treasury("outsider");
    const brokenOwner = await chain.treasury("broken-owner");
    const empty = beginCell().endCell();
    const master = chain.openContract(await CellMaster.fromInit(admin.address, empty, empty));

    await master.send(outsider.getSender(), { value: toNano("0.2") },
      { $$type: "MintCell", queryId: 1n, toAddress: owner.address, cellAmount: 100n });
    assert.equal(await master.getGetTotalSupply(), 0n);
    await master.send(admin.getSender(), { value: toNano("0.2") },
      { $$type: "MintCell", queryId: 2n, toAddress: owner.address, cellAmount: 100n });
    const ownerWallet = chain.openContract(await CellWallet.fromInit(owner.address, master.address));
    const recipientWallet = chain.openContract(await CellWallet.fromInit(recipient.address, master.address));
    assert.equal(await master.getGetTotalSupply(), 100n);
    assert.equal(await ownerWallet.getGetBalance(), 100n);

    await master.send(admin.getSender(), { value: toNano("0.2") },
      { $$type: "MintCell", queryId: 7n, toAddress: owner.address, cellAmount: 0n });
    assert.equal(await master.getGetTotalSupply(), 100n);
    await ownerWallet.send(outsider.getSender(), { value: toNano("0.2") },
      { $$type: "CellInternalTransfer", queryId: 8n, fromAddress: owner.address, cellAmount: 100n });
    assert.equal(await ownerWallet.getGetBalance(), 100n);
    await ownerWallet.send(outsider.getSender(), { value: toNano("0.2") },
      { $$type: "CellTransfer", queryId: 3n, toAddress: recipient.address, cellAmount: 40n });
    assert.equal(await ownerWallet.getGetBalance(), 100n);
    await ownerWallet.send(owner.getSender(), { value: toNano("0.2") },
      { $$type: "CellTransfer", queryId: 9n, toAddress: recipient.address, cellAmount: 101n });
    assert.equal(await ownerWallet.getGetBalance(), 100n);
    await ownerWallet.send(owner.getSender(), { value: toNano("0.2") },
      { $$type: "CellTransfer", queryId: 10n, toAddress: recipient.address, cellAmount: 0n });
    assert.equal(await ownerWallet.getGetBalance(), 100n);
    await ownerWallet.send(owner.getSender(), { value: toNano("0.2") },
      { $$type: "CellTransfer", queryId: 4n, toAddress: recipient.address, cellAmount: 40n });
    assert.equal(await ownerWallet.getGetBalance(), 60n);
    assert.equal(await recipientWallet.getGetBalance(), 40n);

    const brokenWallet = await CellWallet.fromInit(brokenOwner.address, master.address);
    const rejecting = await RejectCellTransfer.fromInit();
    assert.ok(rejecting.init);
    await chain.setShardAccount(brokenWallet.address, createShardAccount({
      address: brokenWallet.address,
      code: rejecting.init.code,
      data: rejecting.init.data,
      balance: toNano("1"),
    }));
    await ownerWallet.send(owner.getSender(), { value: toNano("0.2") },
      { $$type: "CellTransfer", queryId: 5n, toAddress: brokenOwner.address, cellAmount: 10n });
    assert.equal(await ownerWallet.getGetBalance(), 60n);
    await master.send(admin.getSender(), { value: toNano("0.2") },
      { $$type: "MintCell", queryId: 6n, toAddress: brokenOwner.address, cellAmount: 10n });
    assert.equal(await master.getGetTotalSupply(), 100n);
  });
});
