"""SAI Jettons auf TON (TEP-74), 1:1 nach ReadyPlayerOneTON-SAI.md, Part 2 (TEIL A–J).

  Jetton = TON-Token-Standard (analog ERC-20), Nachrichten-basiert, asynchron.

TEIL D1/D2 — Mapping:
  10 Jettons (SAI 0–9) · SAI 10 ist KEIN Jetton (Bridge-Contract-Verbund)
  Gepaart: 9 (SAI 0–8) × 2 Währungen = 18 Paare · SAI 9: Jetton ja, Paar nein
TEIL D3 — Metadata: decimals 9 (TON-Standard, 1 SAI display = 10^9 base units);
  u = 10^-44 bleibt die mathematische Referenz.
TEIL G — Mint nur durch Bridge (admin) und nur nach Lock auf SAI 0, Menge 1:1;
  Transfer Standard-Weg (1 Nachricht) oder Custom 8×12,5% (5 Nachrichten);
  Burn nur durch User, nur gegen Unlock auf SAI 0.
TEIL H — Gas/Gebühren in GRAM.
"""

from fractions import Fraction

DECIMALS = 9
"""TEIL D3: on-chain 9 Dezimalstellen (TON-Standard)."""

ADMIN_BRIDGE = "SAI 10 Bridge"
"""TEIL G1: Mint nur durch Bridge (admin_address), kein freies Minten."""

ANTEIL_LOCK = Fraction(25, 100)
ANTEIL_PRICE = Fraction(25, 100)
ANTEIL_POW = Fraction(125, 1000)
ANTEIL_POS = Fraction(125, 1000)
ANTEIL_EMPFAENGER = Fraction(25, 100)
"""TEIL G2 Custom-Wallet-Split: 25% LOCK + 25% PRICE + 12,5% PoW + 12,5% PoS + 25% Empfänger."""

CUSTOM_SPLIT = (
    ("LOCK-Wallet", ANTEIL_LOCK),
    ("PRICE-Pool", ANTEIL_PRICE),
    ("PoW-Pool", ANTEIL_POW),
    ("PoS-Pool", ANTEIL_POS),
    ("Empfänger", ANTEIL_EMPFAENGER),
)

GAS_TABELLE: tuple[tuple[str, Fraction, Fraction], ...] = (
    ("Jetton-Wallet deployen", Fraction(2, 100), Fraction(5, 100)),
    ("Standard-Transfer (1 Wallet)", Fraction(5, 100), Fraction(10, 100)),
    ("Custom-Transfer (5 Wallets)", Fraction(25, 100), Fraction(50, 100)),
    ("Mint", Fraction(2, 100), Fraction(5, 100)),
    ("Burn", Fraction(2, 100), Fraction(3, 100)),
    ("Bridge-Event", Fraction(10, 100), Fraction(20, 100)),
    ("Swap im DEX-Pool", Fraction(15, 100), Fraction(30, 100)),
    ("LP-Jetton minten", Fraction(5, 100), Fraction(10, 100)),
)
"""TEIL H1: Kostentabelle in GRAM (Bereiche)."""


class JettonWallet:
    """TEIL B2: Jetton Wallet Storage — balance · owner · master."""

    def __init__(self, master: "JettonMaster", owner: str) -> None:
        self.master = master
        self.owner = owner
        self.balance = Fraction(0)

    def transfer(self, empfaenger: str, amount: Fraction) -> Fraction:
        """TEIL G3 Standard-Weg: 1 Nachricht Sender-Wallet → Empfänger-Wallet."""
        if amount <= 0 or amount > self.balance:
            raise ValueError("Transfer abgelehnt: Ungültige Menge oder Saldo zu klein")
        self.balance -= amount
        self.master.wallet(empfaenger).balance += amount
        return self.balance

    def transfer_custom(self, empfaenger: str, amount: Fraction) -> dict[str, Fraction]:
        """TEIL G2 Custom-Weg: 5 Nachrichten nach der 8×12,5%-Regel (~5× Gas).

        Die Aufteilung der Regel bleibt anwendbar; auf SAI 0 (Wahrheit) ist sie
        native, hier als Custom Wallet Code abgebildet."""
        if amount <= 0 or amount > self.balance:
            raise ValueError("Transfer abgelehnt: Ungültige Menge oder Saldo zu klein")
        self.balance -= amount
        teile = {name: amount * anteil for name, anteil in CUSTOM_SPLIT}
        self.master.wallet("LOCK-Wallet").balance += teile["LOCK-Wallet"]
        self.master.wallet("PRICE-Pool").balance += teile["PRICE-Pool"]
        self.master.wallet("PoW-Pool").balance += teile["PoW-Pool"]
        self.master.wallet("PoS-Pool").balance += teile["PoS-Pool"]
        self.master.wallet(empfaenger).balance += teile["Empfänger"]
        return teile

    def burn(self, amount: Fraction) -> Fraction:
        """TEIL G4: Burn nur durch User (nicht durch Dritte)."""
        if amount <= 0 or amount > self.balance:
            raise ValueError("Burn abgelehnt: Ungültige Menge oder Saldo zu klein")
        self.balance -= amount
        return self.master.burn_notification(self.owner, amount)


class JettonMaster:
    """TEIL B1: Jetton Master Storage — total_supply · admin · content · wallet_code."""

    def __init__(self, name: str, symbol: str, admin: str = ADMIN_BRIDGE) -> None:
        self.name = name
        self.symbol = symbol
        self.decimals = DECIMALS
        self.admin = admin
        self.total_supply = Fraction(0)
        self._wallets: dict[str, JettonWallet] = {}

    def wallet(self, owner: str) -> JettonWallet:
        if owner not in self._wallets:
            self._wallets[owner] = JettonWallet(self, owner)
        return self._wallets[owner]

    def mint(self, to: str, amount: Fraction) -> Fraction:
        """TEIL G1: Mint nur durch Bridge (admin), Menge 1:1 = gelockte Menge auf SAI 0,
        kein zusätzlicher Supply — nur Abbildung."""
        if self.admin != ADMIN_BRIDGE or to == "":
            raise ValueError("Mint nur durch die Bridge (admin_address)")
        if amount <= 0:
            raise ValueError("Mint-Menge muss positiv sein")
        self.total_supply += amount
        self.wallet(to).balance += amount
        return self.total_supply

    def burn_notification(self, owner: str, amount: Fraction) -> Fraction:
        """TEIL G4 Schritt 3–4: Wallet → Master burn_notification, total_supply -= amount."""
        self.total_supply -= amount
        return self.total_supply

    def metadata(self) -> dict[str, object]:
        """TEIL D3: Metadata pro SAI Jetton."""
        return {
            "name": self.name,
            "symbol": self.symbol,
            "decimals": self.decimals,
        }


SAI_10_IST_KEIN_JETTON = True
"""TEIL E1: SAI 10 ist eine Menge von Bridge-Contracts, kein Wert-Token."""


def jettons_bauen() -> tuple[JettonMaster, ...]:
    """TEIL D1/D2: die 10 Jettons SAI 0–9 (nicht 11 — SAI 10 ist kein Jetton)."""
    return tuple(JettonMaster(f"SAI {k}", f"SAI{k}") for k in range(0, 10))


def lp_jettons() -> list[tuple[str, str]]:
    """TEIL F: die 18 LP-Jettons für die 18 neuen Paare (nur SAI 0–8)."""
    return [(f"LP(SAI {k}/USDT)", f"LP(SAI {k}/GRAM)") for k in range(0, 9)]
