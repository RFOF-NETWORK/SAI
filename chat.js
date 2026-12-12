"use strict";

(function () {
  var status = document.getElementById("chatStatus");
  var send = document.getElementById("chatSenden");
  var clear = document.getElementById("chatLeeren");
  var input = document.getElementById("chatText");
  var model = document.getElementById("chatModell");
  var transcript = document.getElementById("chatVerlauf");
  var token = null;
  var history = [];
  var version = 0;
  var busy = false;

  function addMessage(role, text) {
    var item = document.createElement("div");
    item.className = "zahl chat-nachricht";
    item.textContent = (role === "user" ? "Du: " : "Ollama: ") + text;
    transcript.appendChild(item);
  }

  clear.addEventListener("click", function () {
    version++;
    history = [];
    transcript.replaceChildren();
    input.value = "";
    status.textContent = token ? "Gespräch gelöscht." : "Lokaler Chat ist nicht verfügbar.";
  });

  send.addEventListener("click", async function () {
    var text = input.value.trim();
    if (!token || busy) { return; }
    if (!text || !model.value.trim()) {
      status.textContent = "Bitte Modell und Nachricht eingeben.";
      return;
    }
    if (history.length >= 40) {
      status.textContent = "Gesprächslimit erreicht. Bitte ein neues Gespräch beginnen.";
      return;
    }
    var currentVersion = version;
    var messages = history.concat([{ role: "user", content: text }]);
    busy = true;
    send.disabled = true;
    status.textContent = "Ollama antwortet …";
    try {
      var response = await fetch("/api/chat", {
        method: "POST",
        headers: { "Content-Type": "application/json", "X-SAI-Token": token },
        body: JSON.stringify({ model: model.value.trim(), messages: messages })
      });
      var data = await response.json();
      if (!response.ok) { throw new Error(data.error || "HTTP " + response.status); }
      if (typeof data.content !== "string" || !data.content) { throw new Error("Leere Antwort"); }
      if (currentVersion !== version) { return; }
      history = messages.concat([{ role: "assistant", content: data.content }]);
      addMessage("user", text);
      addMessage("assistant", data.content);
      input.value = "";
      status.textContent = "Antwort von lokalem Ollama. Nicht automatisch ausführen.";
    } catch (error) {
      if (currentVersion === version) { status.textContent = "Chat fehlgeschlagen: " + error.message; }
    } finally {
      busy = false;
      send.disabled = !token;
    }
  });

  if (location.protocol === "http:" && location.hostname === "127.0.0.1") {
    fetch("/api/chat/session").then(function (response) {
      if (!response.ok) { throw new Error("HTTP " + response.status); }
      return response.json();
    }).then(function (data) {
      if (typeof data.token !== "string" || !data.token) { throw new Error("Sitzungstoken fehlt"); }
      token = data.token;
      send.disabled = false;
      status.textContent = "Lokaler Chat bereit. Ollama und das gewählte Modell müssen verfügbar sein.";
    }).catch(function (error) {
      status.textContent = "Lokaler Chat nicht verfügbar: " + error.message;
    });
  }
}());
