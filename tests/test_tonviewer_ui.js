"use strict";

const assert = require("node:assert/strict");
const fs = require("node:fs");
const path = require("node:path");
const test = require("node:test");
const vm = require("node:vm");

const html = fs.readFileSync(path.join(__dirname, "..", "index.html"), "utf8");
const code = html.slice(html.indexOf("function tvZeile("), html.indexOf("function tvScanne("));

function setup() {
  function element(tag) {
    return {
      tag, children: [], style: {}, textContent: "",
      appendChild(child) { this.children.push(child); },
      set innerHTML(value) { throw new Error("Untrusted HTML: " + value); }
    };
  }
  const box = element("div");
  const context = vm.createContext({
    document: {
      getElementById() { return box; },
      createElement: element,
      createTextNode(text) { return { tag: "#text", textContent: text }; }
    },
    adressePruefen: value => typeof value === "string" && /^0:[0-9a-f]{64}$/.test(value) ? value : null,
    tonviewerUrl: address => "https://tonviewer.com/" + address,
    rohform: () => null,
    spamPruefe: () => null,
    gehoertZuUns: () => false,
    FAKE_DNS: "example.ton"
  });
  vm.runInContext(code, context);
  return { context, box };
}

function descendants(node) {
  return [node, ...(node.children || []).flatMap(descendants)];
}

test("TonAPI-Daten und Titel werden ausschließlich als Text gerendert", () => {
  const { context, box } = setup();
  const payload = "<img src=x onerror=alert(1)>";
  const address = "0:" + "a".repeat(64);
  context.tvRendere(payload, {
    ok: true, adresse: address, status: payload, contract: { type: payload },
    interfaces: [payload], balance: 0
  });
  context.tvRendereDns(payload, {
    ok: true, festcodiert: address, item: { owner: { address: payload } }
  });
  const nodes = descendants(box);
  assert.equal(nodes.filter(node => node.tag === "img").length, 0);
  assert.ok(nodes.filter(node => String(node.textContent).includes(payload)).length >= 5);
  assert.deepEqual(nodes.filter(node => node.tag === "a").map(node => node.href),
    ["https://tonviewer.com/" + address, "https://tonviewer.com/" + address]);
});

test("Tonviewer-Links verwenden ausschließlich gültige Adressen", () => {
  const { context, box } = setup();
  context.tvRendere("Fehler", { ok: false, adresse: "' onclick='alert(1)" });
  context.tvRendereDns("DNS", { ok: true, festcodiert: "javascript:alert(1)" });
  assert.equal(descendants(box).filter(node => node.tag === "a").length, 0);
});

test("Der Mainnet-Viewer verwechselt Testnet und andere Workchains nicht mit Mainnet", () => {
  const rawCode = html.slice(html.indexOf("function rohform("), html.indexOf("function gehoertZuUns("));
  const context = vm.createContext({ atob: input => Buffer.from(input, "base64").toString("binary") });
  vm.runInContext(rawCode, context);

  function address(tag, workchain) {
    const bytes = Buffer.alloc(36);
    bytes[0] = tag;
    bytes[1] = workchain;
    bytes.fill(0x42, 2, 34);
    let crc = 0;
    for (const byte of bytes.subarray(0, 34)) {
      crc ^= byte << 8;
      for (let bit = 0; bit < 8; bit++) {
        crc = (crc & 0x8000) ? ((crc << 1) ^ 0x1021) & 0xffff : (crc << 1) & 0xffff;
      }
    }
    bytes.writeUInt16BE(crc, 34);
    return bytes.toString("base64url");
  }

  assert.equal(context.rohform(address(0x11, 0)), "0:" + "42".repeat(32));
  assert.equal(context.rohform(address(0x51, 0)), "0:" + "42".repeat(32));
  assert.equal(context.rohform(address(0x91, 0)), null);
  assert.equal(context.rohform(address(0x11, 255)), null);
  assert.equal(context.rohform(address(0x01, 0)), null);
});
