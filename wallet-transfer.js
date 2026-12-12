"use strict";

(function () {
  var addressInput = document.getElementById("sendAdresse");
  var amountInput = document.getElementById("sendBetrag");
  var button = document.getElementById("sendStart");
  var external = document.getElementById("sendExtern");
  var status = document.getElementById("sendStatus");
  var account = null;
  var busy = false;
  var version = 0;

  function walletChanged(wallet) {
    var next = wallet && wallet.account;
    account = next && /^(?:0|-1):[0-9a-f]{64}$/i.test(next.address) &&
      (next.chain === "-239" || next.chain === "-3") ? next : null;
    version++;
    button.disabled = !account || busy;
    external.disabled = !account || busy;
    status.textContent = account
      ? "Netzwerk: " + (account.chain === "-239" ? "TON Mainnet" : "TON Testnet") + ". In der Wallet bestätigen."
      : "Bitte eine TON-Wallet auf Mainnet oder Testnet verbinden.";
  }

  function validAddress(address, chain) {
    if (!/^[A-Za-z0-9_-]{48}$/.test(address)) { return false; }
    var decoded;
    try { decoded = atob(address.replace(/-/g, "+").replace(/_/g, "/")); }
    catch (error) { return false; }
    if (decoded.length !== 36) { return false; }
    var tag = decoded.charCodeAt(0);
    if ((tag & 127) !== 17 && (tag & 127) !== 81) { return false; }
    if ((tag >= 128) !== (chain === "-3")) { return false; }
    var workchain = decoded.charCodeAt(1);
    if (workchain !== 0 && workchain !== 255) { return false; }
    var crc = 0;
    for (var i = 0; i < 34; i++) {
      crc ^= decoded.charCodeAt(i) << 8;
      for (var bit = 0; bit < 8; bit++) {
        crc = (crc & 32768) ? ((crc << 1) ^ 4129) & 65535 : (crc << 1) & 65535;
      }
    }
    return crc === (decoded.charCodeAt(34) << 8 | decoded.charCodeAt(35));
  }

  function nanoTon(value) {
    if (!/^(?:0|[1-9]\d{0,14})(?:[.,]\d{1,9})?$/.test(value)) { return null; }
    var parts = value.replace(",", ".").split(".");
    var nano = BigInt(parts[0]) * 1000000000n + BigInt((parts[1] || "").padEnd(9, "0"));
    return nano > 0n ? nano.toString() : null;
  }

  external.addEventListener("click", function () {
    if (!account || busy) { return; }
    if (account.chain !== "-239") {
      status.textContent = "Der externe Tonkeeper-Link ist nur für Mainnet verfügbar.";
      return;
    }
    var destination = addressInput.value.trim();
    var amount = nanoTon(amountInput.value.trim());
    if (!validAddress(destination, account.chain) || !amount) {
      status.textContent = "Bitte gültige Mainnet-Adresse und positiven TON-Betrag eingeben.";
      return;
    }
    location.assign("https://app.tonkeeper.com/transfer/" + encodeURIComponent(destination) + "?amount=" + amount);
  });

  button.addEventListener("click", async function () {
    if (!account || busy) { return; }
    var destination = addressInput.value.trim();
    var amount = nanoTon(amountInput.value.trim());
    if (!validAddress(destination, account.chain)) {
      status.textContent = "Ungültige Adresse oder falsches Netzwerk. Testnet benötigt eine Testnet-Adresse.";
      return;
    }
    if (!amount) {
      status.textContent = "Bitte einen positiven TON-Betrag mit höchstens 9 Nachkommastellen eingeben.";
      return;
    }
    var currentVersion = version;
    busy = true;
    button.disabled = true;
    external.disabled = true;
    status.textContent = "Bitte Transaktion in deiner Wallet prüfen und bestätigen oder ablehnen.";
    try {
      await tonConnect.sendTransaction({
        validUntil: Math.floor(Date.now() / 1000) + 600,
        network: account.chain,
        from: account.address,
        messages: [{ address: destination, amount: amount }]
      });
      if (currentVersion === version) {
        status.textContent = "Wallet-Anfrage abgeschlossen. Die On-chain-Bestätigung bitte im Explorer prüfen.";
      }
    } catch (error) {
      if (currentVersion === version) { status.textContent = "Wallet-Anfrage fehlgeschlagen oder abgelehnt: " + error.message; }
    } finally {
      busy = false;
      button.disabled = !account;
      external.disabled = !account;
    }
  });

  walletChanged(null);
  if (typeof tonConnect !== "undefined" && tonConnect) {
    tonConnect.onStatusChange(walletChanged);
    tonConnect.connectionRestored.then(function () { walletChanged(tonConnect.wallet); })
      .catch(function (error) { status.textContent = "Wallet-Verbindung konnte nicht wiederhergestellt werden: " + error.message; });
  }
}());
