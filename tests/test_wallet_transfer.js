"use strict";

const assert = require("node:assert/strict");
const fs = require("node:fs");
const path = require("node:path");
const test = require("node:test");
const vm = require("node:vm");

const script = fs.readFileSync(path.join(__dirname, "..", "wallet-transfer.js"), "utf8");
const destination = "UQDk-1Gqc4YIC22LTAAZLxomhkyp-V52B0yaeHgmk3t9Lli6";
const account = { address: "0:" + "a".repeat(64), chain: "-239" };

function setup(sendTransaction = async () => ({})) {
  const elements = {};
  for (const id of ["sendAdresse", "sendBetrag", "sendStart", "sendExtern", "sendStatus"]) {
    elements[id] = { value: "", disabled: false, textContent: "",
      addEventListener(event, callback) { this[event] = callback; } };
  }
  let callback;
  const tonConnect = {
    wallet: null, connectionRestored: Promise.resolve(), sendTransaction,
    onStatusChange(fn) { callback = fn; }
  };
  let externalUrl;
  vm.runInNewContext(script, {
    document: { getElementById: id => elements[id] }, tonConnect, BigInt, Date,
    location: { assign(url) { externalUrl = url; } },
    atob: input => Buffer.from(input, "base64").toString("binary")
  });
  return { elements, status(wallet) { callback(wallet); }, externalUrl: () => externalUrl };
}

test("A valid native TON request is bound to the connected account and network", async () => {
  let transaction;
  const env = setup(async request => { transaction = request; });
  await Promise.resolve();
  env.status({ account });
  env.elements.sendAdresse.value = destination;
  env.elements.sendBetrag.value = "1,000000001";
  await env.elements.sendStart.click();
  assert.equal(transaction.from, account.address);
  assert.equal(transaction.network, "-239");
  assert.equal(transaction.messages[0].address, destination);
  assert.equal(transaction.messages[0].amount, "1000000001");
  assert.match(env.elements.sendStatus.textContent, /On-chain-Bestätigung/);
});

test("External Tonkeeper transfer carries the same recipient and nanoTON amount", async () => {
  const env = setup();
  await Promise.resolve();
  env.status({ account });
  env.elements.sendAdresse.value = destination;
  env.elements.sendBetrag.value = "0,25";
  env.elements.sendExtern.click();
  assert.equal(env.externalUrl(), "https://app.tonkeeper.com/transfer/" + destination + "?amount=250000000");
  env.status({ account: { ...account, chain: "-3" } });
  env.elements.sendExtern.click();
  assert.match(env.elements.sendStatus.textContent, /nur für Mainnet/);
});

test("Wrong-network, invalid checksum and invalid amount never reach the wallet", async () => {
  let calls = 0;
  const env = setup(async () => { calls++; });
  await Promise.resolve();
  env.status({ account: { ...account, chain: "-3" } });
  env.elements.sendAdresse.value = destination;
  env.elements.sendBetrag.value = "1";
  await env.elements.sendStart.click();
  env.status({ account });
  env.elements.sendAdresse.value = destination.slice(0, -1) + "A";
  await env.elements.sendStart.click();
  env.elements.sendAdresse.value = destination;
  for (const value of ["0", "0.0000000001", "-1", "1e2"]) {
    env.elements.sendBetrag.value = value;
    await env.elements.sendStart.click();
  }
  assert.equal(calls, 0);
});

test("A disconnected wallet is not re-enabled by a pending request", async () => {
  let resolve;
  const env = setup(() => new Promise(done => { resolve = done; }));
  await Promise.resolve();
  env.status({ account });
  env.elements.sendAdresse.value = destination;
  env.elements.sendBetrag.value = "0.1";
  const pending = env.elements.sendStart.click();
  env.status(null);
  resolve({});
  await pending;
  assert.equal(env.elements.sendStart.disabled, true);
  assert.match(env.elements.sendStatus.textContent, /verbinden/);
});
