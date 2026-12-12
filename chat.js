"use strict";

(function () {
  var status = document.getElementById("chatStatus");
  var send = document.getElementById("chatSenden");
  var clear = document.getElementById("chatLeeren");
  var input = document.getElementById("chatText");
  var model = document.getElementById("chatModell");
  var provider = document.getElementById("chatAnbieter");
  var transcript = document.getElementById("chatVerlauf");
  var localPortal = location.protocol === "http:" && location.hostname === "127.0.0.1";
  var token = null;
  var history = [];
  var version = 0;
  var busy = false;

  function addMessage(role, text, source) {
    var item = document.createElement("div");
    item.className = "zahl chat-nachricht";
    item.textContent = (role === "user" ? "Du: " : source + ": ") + text;
    transcript.appendChild(item);
  }

  function updateProvider() {
    var local = provider.value === "lokal";
    model.disabled = !local;
    send.disabled = busy || (localPortal && !token) || (local && !token);
    if (busy) { return; }
    status.textContent = local
      ? (token ? "Lokaler Chat bereit. Ollama und das Modell müssen verfügbar sein."
        : "Ollama ist nur im lokalen SAI-Portal verfügbar: python -m sai chat-server")
      : "TGRAM-Gastdienst: Beim Senden wird der Gesprächsverlauf extern übertragen. Verfügbarkeit und Kosten bestimmt TGRAM.";
  }

  provider.addEventListener("change", updateProvider);
  clear.addEventListener("click", function () {
    version++;
    history = [];
    transcript.replaceChildren();
    input.value = "";
    updateProvider();
  });

  send.addEventListener("click", async function () {
    var text = input.value.trim();
    var selected = provider.value;
    if (busy || (localPortal && !token) || (selected === "lokal" && !token)) { return; }
    if (!text || (selected === "lokal" && !model.value.trim())) {
      status.textContent = "Bitte Nachricht und gegebenenfalls Modell eingeben.";
      return;
    }
    if (history.length >= 40) {
      status.textContent = "Gesprächslimit erreicht. Bitte ein neues Gespräch beginnen.";
      return;
    }
    var currentVersion = version;
    var messages = history.concat([{ role: "user", content: text }]);
    var prompt = messages.map(function (item) {
      return (item.role === "user" ? "Nutzer: " : "Assistent: ") + item.content;
    }).join("\n\n");
    if (selected === "tgram" && prompt.length > 4000) {
      status.textContent = "Der Verlauf ist für TGRAM zu lang (maximal 4000 Zeichen). Bitte Gespräch löschen.";
      return;
    }
    busy = true;
    send.disabled = true;
    status.textContent = (selected === "lokal" ? "Ollama" : "TGRAM") + " antwortet …";
    try {
      var remote = selected === "tgram";
      var url = remote ? (localPortal ? "/api/tgram" : "https://tgram-tau.vercel.app/api/copilot") : "/api/chat";
      var headers = { "Content-Type": "application/json" };
      if (localPortal) { headers["X-SAI-Token"] = token; }
      var response = await fetch(url, {
        method: "POST",
        headers: headers,
        body: JSON.stringify(remote ? { prompt: prompt, kind: "ai" } : { model: model.value.trim(), messages: messages })
      });
      var data = await response.json();
      if (!response.ok) { throw new Error(data.error || "HTTP " + response.status); }
      var answer = remote ? data.answer : data.content;
      if ((remote && data.ok !== true) || typeof answer !== "string" || !answer || answer.length > 16000) {
        throw new Error("Leere, ungültige oder zu lange Antwort");
      }
      if (currentVersion !== version) { return; }
      history = messages.concat([{ role: "assistant", content: answer }]);
      addMessage("user", text);
      addMessage("assistant", answer, remote ? "TGRAM" : "Ollama");
      input.value = "";
      status.textContent = "Antwort von " + (remote ? "TGRAM" : "lokalem Ollama") + ". Nicht automatisch ausführen.";
    } catch (error) {
      if (currentVersion === version) { status.textContent = "Chat fehlgeschlagen: " + error.message; }
    } finally {
      busy = false;
      send.disabled = (localPortal || provider.value === "lokal") && !token;
    }
  });

  if (localPortal) {
    fetch("/api/chat/session").then(function (response) {
      if (!response.ok) { throw new Error("HTTP " + response.status); }
      return response.json();
    }).then(function (data) {
      if (typeof data.token !== "string" || !data.token) { throw new Error("Sitzungstoken fehlt"); }
      token = data.token;
      updateProvider();
    }).catch(function (error) {
      if (provider.value === "lokal") { status.textContent = "Lokaler Chat nicht verfügbar: " + error.message; }
    });
  } else {
    provider.value = "tgram";
  }
  updateProvider();
}());
