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
      id, hidden: false, disabled: false, textContent: "", attributes, children: [],
      getAttribute(name) { return this.attributes[name]; },
      setAttribute(name, value) { this.attributes[name] = value; },
      removeAttribute(name) { delete this.attributes[name]; },
      appendChild(child) { this.children.push(child); },
      replaceChildren() { this.children = []; },
      addEventListener(event, callback) { this[event] = callback; }
    };
  }
  const elements = Object.fromEntries(["tonBalance", "balanceStatus", "balanceLaden", "jettonsLaden",
    "jettonsStatus", "jettonsListe"].map(id => [id, element(id)]));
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
    document: { getElementById: id => elements[id], querySelectorAll: selector => groups[selector],
      createElement: tag => element(tag), createTextNode: text => ({ textContent: text }) },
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

test("Jetton balances retain exact decimal precision and untrusted metadata is text", async () => {
  const env = setup(async input => {
    assert.equal(input, "https://tonapi.io/v2/accounts/" + encodeURIComponent(address) + "/jettons");
    return { ok: true, json: async () => ({ balances: [
      { balance: "123456789012345678901", jetton: { symbol: "<img>", address: "0:master", decimals: 9 } },
      { balance: "bad", jetton: { symbol: "bad", address: "0:other", decimals: 9 } }
    ] }) };
  });
  await Promise.resolve();
  env.status(wallet());
  await env.elements.jettonsLaden.click();
  const rows = env.elements.jettonsListe.children;
  assert.equal(rows[0].children[0].textContent, "<img>");
  assert.match(rows[0].children[1].textContent, /123456789012,345678901/);
  assert.match(rows[1].children[1].textContent, /Guthaben ungültig/);
  assert.match(env.elements.jettonsStatus.textContent, /nicht bestätigt/);
});

test("A Jetton response for a disconnected account is ignored", async () => {
  let resolveFetch;
  const env = setup(() => new Promise(resolve => { resolveFetch = resolve; }));
  await Promise.resolve();
  env.status(wallet());
  const pending = env.elements.jettonsLaden.click();
  env.status(null);
  resolveFetch({ ok: true, json: async () => ({ balances: [{ balance: "1", jetton: { decimals: 9 } }] }) });
  await pending;
  assert.equal(env.elements.jettonsListe.children.length, 0);
  assert.equal(env.elements.jettonsStatus.textContent, "Nicht geladen");
});
