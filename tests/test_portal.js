"use strict";

const assert = require("node:assert/strict");
const fs = require("node:fs");
const path = require("node:path");
const test = require("node:test");
const vm = require("node:vm");

const script = fs.readFileSync(path.join(__dirname, "..", "portal.js"), "utf8");

function setup(fetch) {
  function element(id, attributes = {}) {
    return {
      id, hidden: false, disabled: false, textContent: "", attributes,
      getAttribute(name) { return this.attributes[name]; },
      setAttribute(name, value) { this.attributes[name] = value; },
      removeAttribute(name) { delete this.attributes[name]; },
      addEventListener(event, callback) { this[event] = callback; }
    };
  }
  const elements = Object.fromEntries(["tonBalance", "balanceStatus", "balanceLaden"].map(id => [id, element(id)]));
  const pages = ["dashboard", "profil", "wallet"].map(id => element(id));
  const links = pages.map(page => element("", { "data-page-link": page.id }));
  const panels = ["sai", "ton", "github"].map(id => element("markt-" + id));
  const markets = ["sai", "ton", "github"].map(id => element("", { "data-market": id }));
  const addresses = [element("")];
  const groups = { "[data-page]": pages, "[data-page-link]": links, "[data-market-panel]": panels,
    "[data-market]": markets, "[data-wallet-address]": addresses };
  const location = { hash: "#wallet" };
  const window = { addEventListener(event, callback) { this[event] = callback; } };
  let statusCallback;
  const tonConnect = {
    wallet: null,
    connectionRestored: Promise.resolve(),
    onStatusChange(callback) { statusCallback = callback; }
  };
  vm.runInNewContext(script, {
    document: { getElementById: id => elements[id], querySelectorAll: selector => groups[selector] },
    location, window, tonConnect, fetch, BigInt, Number, String, encodeURIComponent
  });
  return { elements, pages, links, panels, markets, addresses, location, window, tonConnect,
    status(wallet) { statusCallback(wallet); } };
}

const address = "0:" + "a".repeat(64);
const wallet = (chain = "-239") => ({ account: { address, chain } });

test("Navigation and market selection show only the selected panel", async () => {
  const env = setup();
  await Promise.resolve();
  assert.equal(env.pages.find(page => page.id === "wallet").hidden, false);
  assert.equal(env.pages.find(page => page.id === "dashboard").hidden, true);
  env.markets[1].click();
  assert.deepEqual(env.panels.map(panel => panel.hidden), [true, false, true]);
  env.location.hash = "#unknown";
  env.window.hashchange();
  assert.equal(env.pages[0].hidden, false);
});

test("TON balance uses the connected network and preserves nanoTON precision", async () => {
  let url;
  const env = setup(async input => {
    url = input;
    return { ok: true, json: async () => ({ balance: 1234567890 }) };
  });
  await Promise.resolve();
  env.status(wallet("-3"));
  await env.elements.balanceLaden.click();
  assert.equal(url, "https://testnet.tonapi.io/v2/accounts/" + encodeURIComponent(address));
  assert.equal(env.elements.tonBalance.textContent, "1,23456789 TON");
  assert.match(env.elements.balanceStatus.textContent, /Testnet/);
});

test("Unknown networks and imprecise API balances are rejected", async () => {
  let calls = 0;
  const env = setup(async () => {
    calls++;
    return { ok: true, json: async () => ({ balance: Number.MAX_SAFE_INTEGER + 1 }) };
  });
  await Promise.resolve();
  env.status(wallet("unknown"));
  await env.elements.balanceLaden.click();
  assert.equal(calls, 0);
  assert.match(env.elements.balanceStatus.textContent, /Unbekanntes/);
  env.status(wallet());
  await env.elements.balanceLaden.click();
  assert.equal(env.elements.tonBalance.textContent, "Nicht verfügbar");
  assert.match(env.elements.balanceStatus.textContent, /nicht exakt/);
});

test("A balance response from a disconnected wallet is ignored", async () => {
  let resolveFetch;
  const env = setup(() => new Promise(resolve => { resolveFetch = resolve; }));
  await Promise.resolve();
  env.status(wallet());
  const pending = env.elements.balanceLaden.click();
  env.status(null);
  resolveFetch({ ok: true, json: async () => ({ balance: 1000000000 }) });
  await pending;
  assert.equal(env.elements.tonBalance.textContent, "Nicht geladen");
  assert.equal(env.addresses[0].textContent, "Keine Wallet verbunden");
});
