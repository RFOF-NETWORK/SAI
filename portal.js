"use strict";

(function () {
  var address = null;
  var network = null;
  var requestVersion = 0;
  var balance = document.getElementById("tonBalance");
  var balanceStatus = document.getElementById("balanceStatus");
  var balanceButton = document.getElementById("balanceLaden");

  function showPage() {
    var page = location.hash.slice(1) || "dashboard";
    var pages = document.querySelectorAll("[data-page]");
    var found = Array.prototype.some.call(pages, function (item) { return item.id === page; });
    if (!found) { page = "dashboard"; }
    pages.forEach(function (item) { item.hidden = item.id !== page; });
    document.querySelectorAll("[data-page-link]").forEach(function (link) {
      if (link.getAttribute("data-page-link") === page) {
        link.setAttribute("aria-current", "page");
      } else {
        link.removeAttribute("aria-current");
      }
    });
  }

  function showMarket(name) {
    document.querySelectorAll("[data-market-panel]").forEach(function (panel) {
      panel.hidden = panel.id !== "markt-" + name;
    });
    document.querySelectorAll("[data-market]").forEach(function (button) {
      button.setAttribute("aria-pressed", String(button.getAttribute("data-market") === name));
    });
  }

  function walletChanged(wallet) {
    var account = wallet && wallet.account;
    address = account && /^(?:0|-1):[0-9a-f]{64}$/i.test(account.address) ? account.address : null;
    network = address ? account.chain : null;
    requestVersion++;
    balance.textContent = "Nicht geladen";
    balanceButton.disabled = !address;
    balanceStatus.textContent = address
      ? "Abfrage über TonAPI; dabei wird deine Wallet-Adresse an TonAPI gesendet."
      : "Keine Wallet verbunden.";
    document.querySelectorAll("[data-wallet-address]").forEach(function (item) {
      item.textContent = address || "Keine Wallet verbunden";
    });
  }

  async function loadBalance() {
    if (!address) {
      balanceStatus.textContent = "Bitte zuerst eine Wallet verbinden.";
      return;
    }
    var host = network === "-239" ? "https://tonapi.io" :
      network === "-3" ? "https://testnet.tonapi.io" : null;
    if (!host) {
      balanceStatus.textContent = "Unbekanntes TON-Netzwerk; Guthaben wird nicht abgefragt.";
      return;
    }
    var version = ++requestVersion;
    var requestedAddress = address;
    balance.textContent = "Wird geladen …";
    balanceStatus.textContent = "TonAPI wird abgefragt …";
    try {
      var response = await fetch(host + "/v2/accounts/" + encodeURIComponent(requestedAddress));
      if (!response.ok) { throw new Error("HTTP " + response.status); }
      var result = await response.json();
      if (!Number.isSafeInteger(result.balance) || result.balance < 0) {
        throw new Error("ungültiges oder nicht exakt darstellbares Guthaben");
      }
      if (version !== requestVersion) { return; }
      var nano = BigInt(result.balance);
      var fraction = String(nano % 1000000000n).padStart(9, "0").replace(/0+$/, "");
      balance.textContent = String(nano / 1000000000n) + (fraction ? "," + fraction : "") + " TON";
      balanceStatus.textContent = "Quelle: TonAPI · " + (network === "-239" ? "Mainnet" : "Testnet") + " · kein Eigentumsnachweis";
    } catch (error) {
      if (version !== requestVersion) { return; }
      balance.textContent = "Nicht verfügbar";
      balanceStatus.textContent = "TON-Guthaben konnte nicht geladen werden: " + error.message;
    }
  }

  window.addEventListener("hashchange", showPage);
  document.querySelectorAll("[data-market]").forEach(function (button) {
    button.addEventListener("click", function () { showMarket(button.getAttribute("data-market")); });
  });
  balanceButton.addEventListener("click", loadBalance);
  showPage();
  showMarket("sai");
  walletChanged(null);
  if (typeof tonConnect !== "undefined" && tonConnect) {
    tonConnect.onStatusChange(walletChanged);
    tonConnect.connectionRestored.then(function () {
      walletChanged(tonConnect.wallet);
    }).catch(function (error) {
      balanceStatus.textContent = "Wallet-Verbindung konnte nicht wiederhergestellt werden: " + error.message;
    });
  }
}());
