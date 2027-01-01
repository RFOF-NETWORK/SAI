"use strict";

const assert = require("node:assert/strict");
const fs = require("node:fs");
const path = require("node:path");
const test = require("node:test");
const vm = require("node:vm");

const html = fs.readFileSync(path.join(__dirname, "..", "index.html"), "utf8");
const script = html.match(/<script>([\s\S]*)<\/script>/)[1];
const walletCode = script.slice(
  script.indexOf("var verbundeneAdresse = null;"),
  script.indexOf("/* ══════════════ SICHT:")
);
const startup = script.slice(script.indexOf('document.getElementById("gateVerbinden").addEventListener'));

function setup(options = {}) {
  const elements = {};
  for (const id of ["gate", "app", "gateStatus", "gateVerbinden", "proofKnopf", "trennenKnopf", "verbundenAnzeige", "verbundenZeile", "sichtStatus"]) {
    elements[id] = { style: {}, hidden: id === "app", disabled: id === "gateVerbinden", textContent: "",
      addEventListener(event, callback) { this[event] = callback; } };
  }
  let live = 0;
  let opened = 0;
  let disconnected = 0;
  let statusCallback;
  class TonConnectUI {
    constructor() {
      this.connected = false;
      this.connectionRestored = options.restoreError
        ? Promise.reject(new Error("offline")) : Promise.resolve(false);
    }
    onStatusChange(callback) { statusCallback = callback; }
    setConnectRequestParameters(parameter) { this.proofAnfrage = parameter; }
    async openModal() {
      if (options.modalError) { throw new Error("offline"); }
      opened++;
    }
    async disconnect() { disconnected++; }
  }
  const context = vm.createContext({
    document: { getElementById: id => elements[id] },
    TON_CONNECT_UI: options.noSdk ? undefined : { TonConnectUI },
    startLive() { live++; },
    sicht: "ADMIN",
    sichtSetzen(value) { context.sicht = value; }
  });
  vm.runInContext(walletCode + startup, context);
  return { context, elements, status: wallet => statusCallback(wallet),
    counts: () => ({ live, opened, disconnected }) };
}

test("Wallet-Verbindung und Trennung aktualisieren die Ansicht", async () => {
  const env = setup();
  await Promise.resolve();
  assert.equal(env.elements.gateVerbinden.disabled, false);
  await env.elements.gateVerbinden.click();
  assert.equal(env.counts().opened, 1);
  const address = "0:" + "a".repeat(64);
  env.status({ account: { address } });
  assert.equal(env.elements.app.hidden, false);
  assert.equal(env.elements.verbundenAnzeige.textContent, address);
  assert.equal(env.counts().live, 1);
  await env.elements.trennenKnopf.click();
  assert.equal(env.counts().disconnected, 1);
  assert.equal(env.elements.app.hidden, true);
  assert.equal(env.context.sicht, "USER");
  assert.equal(env.context.verbundeneAdresse, null);
});

test("Ungültige Wallet-Daten schalten die Ansicht nicht frei", async () => {
  const env = setup();
  await Promise.resolve();
  env.status({ account: { address: "beliebig" } });
  assert.equal(env.elements.app.hidden, true);
  assert.match(env.elements.gateStatus.textContent, /keine gültige Adresse/);
});

test("SDK- und Popup-Fehler werden angezeigt", async () => {
  const missing = setup({ noSdk: true });
  assert.equal(missing.elements.gateVerbinden.disabled, true);
  assert.match(missing.elements.gateStatus.textContent, /nicht geladen/);
  const failed = setup({ modalError: true });
  await Promise.resolve();
  await failed.elements.gateVerbinden.click();
  assert.match(failed.elements.gateStatus.textContent, /offline/);
});

test("Fehler beim Wiederherstellen verhindern einen neuen Verbindungsversuch nicht", async () => {
  const env = setup({ restoreError: true });
  await new Promise(resolve => setImmediate(resolve));
  assert.equal(env.elements.app.hidden, true);
  assert.equal(env.elements.gateVerbinden.disabled, false);
  assert.match(env.elements.gateStatus.textContent, /offline/);
  await env.elements.gateVerbinden.click();
  assert.equal(env.counts().opened, 1);
});

test("Verbindung fordert einen tonProof an (setConnectRequestParameters)", async () => {
  const env = setup();
  await Promise.resolve();
  await env.elements.gateVerbinden.click();
  const stub = env.context.tonConnect;
  assert.ok(stub.proofAnfrage);
  assert.match(stub.proofAnfrage.value.tonProof, /^sai-portal-/);
});

test("ton_proof-Export baut die CLI-kompatible Proof-Datei", async () => {
  const env = setup();
  await Promise.resolve();
  const address = "0:" + "b".repeat(64);
  env.status({
    account: { address, publicKey: "ab".repeat(32) },
    connectItems: { tonProof: { timestamp: "1700000000", domain: { value: "sai.ton" }, signature: "AAEC", payload: "sai" } },
  });
  const daten = env.context.proofDatenErzeugen();
  assert.ok(daten);
  assert.deepEqual(Object.keys(daten).sort(), ["address", "erwarteteDomain", "proof", "publicKey"]);
  assert.equal(daten.address, address);
  assert.equal(daten.publicKey, "ab".repeat(32));
  assert.equal(daten.proof.payload, "sai");
});

test("Verbindung ohne ton_proof liefert keine Proof-Daten (ehrlich)", async () => {
  const env = setup();
  await Promise.resolve();
  env.status({ account: { address: "0:" + "c".repeat(64) } });
  assert.equal(env.context.proofDatenErzeugen(), null);
});
