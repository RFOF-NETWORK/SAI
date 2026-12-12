"use strict";

(function () {
  var video = document.getElementById("qrVideo");
  var startButton = document.getElementById("qrStart");
  var stopButton = document.getElementById("qrStop");
  var status = document.getElementById("qrStatus");
  var stream = null;
  var generation = 0;
  var timer = null;

  function stop(message) {
    generation++;
    if (timer !== null) { clearTimeout(timer); timer = null; }
    if (stream) { stream.getTracks().forEach(function (track) { track.stop(); }); }
    stream = null;
    video.srcObject = null;
    video.hidden = true;
    startButton.disabled = false;
    stopButton.disabled = true;
    status.textContent = message || "Kamera ist ausgeschaltet.";
  }

  async function scan(detector, current) {
    try {
      var codes = await detector.detect(video);
      if (current !== generation) { return; }
      var address = codes.map(function (code) { return code.rawValue || ""; }).find(function (value) {
        return /^[A-Za-z0-9_-]{48}$/.test(value);
      });
      if (address) {
        document.getElementById("sendAdresse").value = address;
        document.getElementById("sendBetrag").value = "";
        document.getElementById("sendStatus").textContent = "Gescannte Adresse: Netzwerk und Empfänger prüfen; Betrag eingeben.";
        stop("Adresse übernommen. Kamera ist ausgeschaltet.");
        location.hash = "#senden";
        return;
      }
      if (codes.length) {
        status.textContent = "Kein QR-Code mit reiner TON-Adresse. Zahlungslinks und andere Inhalte werden nicht übernommen.";
      }
      timer = setTimeout(function () { scan(detector, current); }, 300);
    } catch (error) {
      if (current === generation) { stop("QR-Scan fehlgeschlagen: " + error.message); }
    }
  }

  startButton.addEventListener("click", async function () {
    if (location.hash !== "#qr-scannen" || startButton.disabled) { return; }
    if (typeof BarcodeDetector === "undefined" || !navigator.mediaDevices || !navigator.mediaDevices.getUserMedia) {
      status.textContent = "QR-Scan wird von diesem Browser nicht unterstützt. Bitte Adresse manuell eingeben.";
      return;
    }
    startButton.disabled = true;
    stopButton.disabled = false;
    status.textContent = "Kamerazugriff wird angefragt …";
    var current = ++generation;
    try {
      var detector = new BarcodeDetector({ formats: ["qr_code"] });
      var camera = await navigator.mediaDevices.getUserMedia({ video: { facingMode: "environment" }, audio: false });
      if (current !== generation || location.hash !== "#qr-scannen" || document.hidden) {
        camera.getTracks().forEach(function (track) { track.stop(); });
        return;
      }
      stream = camera;
      video.srcObject = stream;
      video.hidden = false;
      await video.play();
      if (current !== generation) { return; }
      status.textContent = "Kamera aktiv. Reine TON-Adresse als QR-Code vor die Kamera halten.";
      scan(detector, current);
    } catch (error) {
      if (current === generation) { stop("Kamera konnte nicht gestartet werden: " + error.message); }
    }
  });

  stopButton.addEventListener("click", function () { stop(); });
  window.addEventListener("hashchange", function () {
    if (location.hash !== "#qr-scannen") { stop(); }
  });
  window.addEventListener("pagehide", function () { stop(); });
  document.addEventListener("visibilitychange", function () { if (document.hidden) { stop(); } });
  if (typeof tonConnect !== "undefined" && tonConnect) {
    tonConnect.onStatusChange(function (wallet) { if (!wallet) { stop(); } });
  }
}());
