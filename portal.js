"use strict";

(function () {
  var address = null;
  var network = null;
  var requestVersion = 0;
  var jettonVersion = 0;
  var balance = document.getElementById("tonBalance");
  var balanceStatus = document.getElementById("balanceStatus");
  var balanceButton = document.getElementById("balanceLaden");
  var jettonButton = document.getElementById("jettonsLaden");
  var jettonStatus = document.getElementById("jettonsStatus");
  var jettonList = document.getElementById("jettonsListe");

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
    jettonVersion++;
    balance.textContent = "Nicht geladen";
    balanceButton.disabled = !address;
    jettonButton.disabled = !address;
    jettonList.replaceChildren();
    jettonStatus.textContent = "Nicht geladen";
    balanceStatus.textContent = address
      ? "Abfrage über TonAPI; dabei wird deine Wallet-Adresse an TonAPI gesendet."
      : "Keine Wallet verbunden.";
    document.querySelectorAll("[data-wallet-address]").forEach(function (item) {
      item.textContent = address || "Keine Wallet verbunden";
    });
  }

  function displayJettonAmount(amount, decimals) {
    if (typeof amount !== "string" || !/^\d{1,100}$/.test(amount) ||
        !Number.isInteger(decimals) || decimals < 0 || decimals > 255) {
      return null;
    }
    var digits = BigInt(amount).toString().padStart(decimals + 1, "0");
    if (!decimals) { return digits; }
    var fraction = digits.slice(-decimals).replace(/0+$/, "");
    return digits.slice(0, -decimals) + (fraction ? "," + fraction : "");
  }

  async function loadJettons() {
    if (!address) {
      jettonStatus.textContent = "Bitte zuerst eine Wallet verbinden.";
      return;
    }
    var host = network === "-239" ? "https://tonapi.io" :
      network === "-3" ? "https://testnet.tonapi.io" : null;
    if (!host) {
      jettonStatus.textContent = "Unbekanntes TON-Netzwerk; Jettons werden nicht abgefragt.";
      return;
    }
    var version = ++jettonVersion;
    jettonList.replaceChildren();
    jettonStatus.textContent = "Jettons werden über TonAPI geladen …";
    try {
      var response = await fetch(host + "/v2/accounts/" + encodeURIComponent(address) + "/jettons");
      if (!response.ok) { throw new Error("HTTP " + response.status); }
      var result = await response.json();
      if (!Array.isArray(result.balances) || result.balances.length > 1000) {
        throw new Error("Ungültige Jetton-Liste");
      }
      if (version !== jettonVersion) { return; }
      result.balances.forEach(function (item) {
        var token = item && item.jetton;
        var amount = token ? displayJettonAmount(item.balance, token.decimals) : null;
        var row = document.createElement("div");
        var title = document.createElement("strong");
        var master = document.createElement("code");
        title.textContent = token && typeof token.symbol === "string" ? token.symbol.slice(0, 40) : "Unbekannter Jetton";
        master.textContent = token && typeof token.address === "string" ? token.address.slice(0, 128) : "Master-Adresse fehlt";
        row.appendChild(title);
        row.appendChild(document.createTextNode(": " + (amount === null ? "Guthaben ungültig" : amount) + " · Master: "));
        row.appendChild(master);
        jettonList.appendChild(row);
      });
      jettonStatus.textContent = result.balances.length + " Jetton(s) laut TonAPI; Namen und Identität nicht bestätigt. Die API kann Ergebnisse begrenzen.";
    } catch (error) {
      if (version !== jettonVersion) { return; }
      jettonStatus.textContent = "Jettons konnten nicht geladen werden: " + error.message;
    }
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
  jettonButton.addEventListener("click", loadJettons);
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
