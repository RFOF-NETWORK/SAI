"use strict";

const assert = require("node:assert/strict");
const fs = require("node:fs");
const path = require("node:path");
const test = require("node:test");
const vm = require("node:vm");

const script = fs.readFileSync(path.join(__dirname, "..", "qr-scan.js"), "utf8");
const address = "UQDk-1Gqc4YIC22LTAAZLxomhkyp-V52B0yaeHgmk3t9Lli6";

function setup({ codes = [], camera, unsupported = false } = {}) {
  const elements = {};
  for (const id of ["qrVideo", "qrStart", "qrStop", "qrStatus", "sendAdresse", "sendBetrag", "sendStatus"]) {
    elements[id] = { value: "", disabled: false, hidden: false, textContent: "",
      addEventListener(event, callback) { this[event] = callback; },
      async play() {} };
  }
  elements.sendBetrag.value = "100";
  const listeners = {};
  const document = { hidden: false, getElementById: id => elements[id],
    addEventListener(event, callback) { listeners[event] = callback; } };
  const window = { addEventListener(event, callback) { listeners[event] = callback; } };
  const location = { hash: "#qr-scannen" };
  let stopped = 0;
  const stream = { getTracks() { return [{ stop() { stopped++; } }]; } };
  const context = {
    document, window, location,
    navigator: { mediaDevices: { getUserMedia: camera || (async () => stream) } },
    setTimeout() { return 1; }, clearTimeout() {},
    tonConnect: { onStatusChange(fn) { listeners.wallet = fn; } }
  };
  if (!unsupported) context.BarcodeDetector = class {
    async detect() { return codes.map(rawValue => ({ rawValue })); }
  };
  vm.runInNewContext(script, context);
  return { elements, listeners, location, document, stream, stopped: () => stopped };
}

test("Scanning a bare address stops the camera, clears the amount and never sends", async () => {
  const env = setup({ codes: [address] });
  await env.elements.qrStart.click();
  await new Promise(resolve => setImmediate(resolve));
  assert.equal(env.elements.sendAdresse.value, address);
  assert.equal(env.elements.sendBetrag.value, "");
  assert.equal(env.location.hash, "#senden");
  assert.equal(env.stopped(), 1);
  assert.match(env.elements.sendStatus.textContent, /prüfen/);
});

test("Payment links with amount or payload are not silently interpreted", async () => {
  const env = setup({ codes: ["ton://transfer/" + address + "?amount=1000000000"] });
  await env.elements.qrStart.click();
  await new Promise(resolve => setImmediate(resolve));
  assert.equal(env.elements.sendAdresse.value, "");
  assert.equal(env.elements.sendBetrag.value, "100");
  assert.match(env.elements.qrStatus.textContent, /nicht übernommen/);
  env.elements.qrStop.click();
  assert.equal(env.stopped(), 1);
});

test("Camera permission resolving after navigation is immediately stopped", async () => {
  let resolveCamera;
  const env = setup({ camera: () => new Promise(resolve => { resolveCamera = resolve; }) });
  const pending = env.elements.qrStart.click();
  env.location.hash = "#wallet";
  env.listeners.hashchange();
  resolveCamera(env.stream);
  await pending;
  assert.equal(env.stopped(), 1);
  assert.equal(env.elements.qrVideo.srcObject, null);
});

test("Unsupported browsers show a manual-entry message without requesting a camera", async () => {
  const env = setup({ unsupported: true, camera: () => { throw new Error("unexpected"); } });
  await env.elements.qrStart.click();
  assert.match(env.elements.qrStatus.textContent, /nicht unterstützt/);
});
