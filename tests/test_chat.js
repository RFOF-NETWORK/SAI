"use strict";

const assert = require("node:assert/strict");
const fs = require("node:fs");
const path = require("node:path");
const test = require("node:test");
const vm = require("node:vm");

const script = fs.readFileSync(path.join(__dirname, "..", "chat.js"), "utf8");

function setup(location) {
  const elements = {};
  for (const id of ["chatStatus", "chatSenden", "chatLeeren", "chatText", "chatModell", "chatAnbieter", "chatVerlauf"]) {
    elements[id] = { value: "", disabled: false, textContent: "", children: [],
      addEventListener(event, callback) { this[event] = callback; },
      appendChild(child) { this.children.push(child); },
      replaceChildren() { this.children = []; } };
  }
  elements.chatAnbieter.value = "lokal";
  elements.chatModell.value = "model";
  const requests = [];
  async function fetch(url, options) {
    requests.push({ url, options });
    if (url === "/api/chat/session") return { ok: true, json: async () => ({ token: "session" }) };
    if (url === "/api/chat") return { ok: true, json: async () => ({ content: "lokale Antwort" }) };
    return { ok: true, json: async () => ({ ok: true, answer: "TGRAM Antwort" }) };
  }
  vm.runInNewContext(script, {
    document: { getElementById: id => elements[id], createElement: () => ({}) }, location, fetch
  });
  return { elements, requests };
}

test("Switching providers does not send data; TGRAM receives the conversation only on submit", async () => {
  const env = setup({ protocol: "http:", hostname: "127.0.0.1" });
  await new Promise(resolve => setImmediate(resolve));
  env.elements.chatText.value = "Erste Frage";
  await env.elements.chatSenden.click();
  assert.equal(env.requests[1].url, "/api/chat");
  env.elements.chatAnbieter.value = "tgram";
  env.elements.chatAnbieter.change();
  assert.equal(env.requests.length, 2);
  env.elements.chatText.value = "Folgefrage";
  await env.elements.chatSenden.click();
  assert.equal(env.requests[2].url, "/api/tgram");
  const body = JSON.parse(env.requests[2].options.body);
  assert.match(body.prompt, /Erste Frage/);
  assert.match(body.prompt, /lokale Antwort/);
  assert.match(body.prompt, /Folgefrage/);
  assert.equal(env.elements.chatVerlauf.children[3].textContent, "TGRAM: TGRAM Antwort");
});

test("Pages uses the TGRAM API directly and keeps local Ollama unavailable", async () => {
  const env = setup({ protocol: "https:", hostname: "rfof-network.github.io" });
  assert.equal(env.elements.chatAnbieter.value, "tgram");
  env.elements.chatText.value = "Hallo";
  await env.elements.chatSenden.click();
  assert.equal(env.requests[0].url, "https://tgram-tau.vercel.app/api/copilot");
  env.elements.chatAnbieter.value = "lokal";
  env.elements.chatAnbieter.change();
  assert.equal(env.elements.chatSenden.disabled, true);
});
