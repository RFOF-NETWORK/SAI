"""UI-Renderer — die 9 Frontend-Specs als Text-Ansichten aus live Engine-Werten.

Siehe fullstack/frontend/ui_*.md und fullstack/backend/fullstack_verbindung.md:
  Frontend rendert NUR, Backend rechnet — Verbindung über die Engine-Module (eigen).
  Alle Werte exakt (Fraction), keine Floats. Text-basiert (Stdlib, kein Framework).

  dashboard | chains | coins | lock_vermietung | rewards | ki_status | charts_81 | user | ux_flows
"""

from fractions import Fraction

from sai.core.chain_manager import ChainManager
from sai.core.charts import ChartRegistry
from sai.core.crossover import finde_t_stern
from sai.core.ki_rate_engine import beschleunigung, zweite_beschleunigung
from sai.core.konstanten import TONNE, U, BASIS_APY
from sai.core.lock_manager import LockManager, VERMIETUNG_MODI
from sai.core.reward_engine import apy, reward_rate

ANSICHTEN = (
    "dashboard",
    "chains",
    "coins",
    "lock_vermietung",
    "rewards",
    "ki_status",
    "charts_81",
    "user",
    "ux_flows",
)


def _kasten(titel: str, zeilen: list[str], breite: int = 66) -> list[str]:
    ausgabe = ["┌" + "─" * (breite - 2) + "┐", f"│ {titel:<{breite - 4}} │"]
    for z in zeilen:
        ausgabe.append(f"│ {z:<{breite - 4}} │")
    ausgabe.append("└" + "─" * (breite - 2) + "┘")
    return ausgabe


def dashboard() -> list[str]:
    lock = LockManager()
    t_stern = finde_t_stern()
    return _kasten(
        "UI — DASHBOARD (Hauptansicht)",
        [
            f"KI-STATUS: ● LÄUFT · Rate r(9) = {reward_rate(9)} · u = 10^-44",
            f"Supply Total (Zyklus 3): {9 * 48427562}u · Tonne: {TONNE}u = 1 Ganzes",
            f"Crossover t*: {'✓ PASSIERT (zwischen Zyklus 1 und 2)' if t_stern else 'noch nicht'} (t*={t_stern})",
            f"LOCK: 12,5%{lock.aktiv} aktiv ⟷ wartend · vereint 25% = Cloud-Speicher",
            f"User-Modus: BEOBACHTER · Aktionen: Zuschauen | Vermieten",
            "9 CHAINS: alle aktiv · 9 × 40° ≡ 360°",
        ],
    )


def chains() -> list[str]:
    cm = ChainManager()
    zeilen = [f"C{k}: {c.sektor_start}°–{c.sektor_ende}° · Genesis {c.genesis}u · ● aktiv" for k, c in cm.chains.items()]
    zeilen.append(f"Supply_total(4) = 9·(4+1)·u = {cm.supply_total(4)}u · Routing ⌊θ/40°⌋+1")
    return _kasten("UI — CHAINS (9 Sektoren à 40°)", zeilen)


def coins() -> list[str]:
    lock = LockManager()
    return _kasten(
        "UI — COINS (8×12,5% = 100%)",
        [
            "SUPPLY 25% ↑↑ · PRICE 25% rel. · LOCK 25% ↑↑ · PoW 12,5% · PoS 12,5%",
            f"LOCK: 12,5%{lock.aktiv} aktiv ⟷ 12,5%{'B' if lock.aktiv == 'A' else 'A'} wartend (abwechselnd)",
            "Kein Burning · LOCK permanent · SAI 1–9 · SAI 10 = Side Chain (nicht gepaart)",
        ],
    )


def lock_vermietung() -> list[str]:
    lock = LockManager()
    return _kasten(
        "UI — LOCK / VERMIETUNG",
        [
            f"LOCK: 12,5%{lock.aktiv} ⟷ 12,5%{'B' if lock.aktiv == 'A' else 'A'} · Block {lock.block}",
            "Vereint 25% = vermietbarer Cloud-Speicher",
            f"Vermietungs-Modi: {VERMIETUNG_MODI[0]} Reward | {VERMIETUNG_MODI[1]} Speicher | {VERMIETUNG_MODI[2]}",
            "Cell Cloud: +9 Zellen pro Sperrung · Miete → 12,5% ewiges Eigentum",
            "Status: SIMULATION",
        ],
    )


def rewards() -> list[str]:
    return _kasten(
        "UI — REWARDS (PoW/PoS)",
        [
            "PoW: reward = 1u·9^t · Hash < Target · r(t+1) = 9·r(t)",
            f"PoS: APY @ u = 12,5% · APY(Zyklus 1) = {apy(1)}",
            f"Beschleunigung: 8·9^t (t=9: {beschleunigung(9)}) · zweite: 64·9^t",
            f"Crossover t* = {finde_t_stern()} (zwischen Zyklus 1 und 2)",
        ],
    )


def ki_status() -> list[str]:
    return _kasten(
        "UI — KI-STATUS",
        [
            "KI := SYSTEM · kein User · SAI = eAI (evolutionary AI)",
            f"Rate r(t) = 9^t · r(9) = {reward_rate(9)}",
            f"Beschleunigung r'(t) = 8·9^t → t=9: {beschleunigung(9)}",
            f"Zweite Beschleunigung 64·9^t → t=9: {zweite_beschleunigung(9)}",
            f"Basis-APY: {BASIS_APY} · APY↓ = nur Systemanpassung",
        ],
    )


def charts_81() -> list[str]:
    r = ChartRegistry()
    b = r.bilanz()
    return _kasten(
        "UI — CHARTS",
        [
            f"ALT: 81 = 9 Single + 36 Paar + 36 LP (SAI 1–9 untereinander)",
            f"NEU: 37 = 18 Paare (SAI 0–8 × USDT/GRAM) + 18 LP + 1 SAI 0/USD",
            f"TOTAL: {b['total']} · ohne SAI-0-Single: {b['alt'] + b['neu_ohne_sai0_single']}",
        ],
    )


def user() -> list[str]:
    return _kasten(
        "UI — USER",
        [
            "Modus: BEOBACHTER ⟷ VERMIETER (POST /api/user/mode)",
            "Beobachter: Zuschauen · Vermieter: Zellen vermieten, ewiges Eigentum",
            "SAI Login (eigen) ⟷ Telegram Login (fremd) · SAI Connect ⟷ TON Connect",
        ],
    )


def ux_flows() -> list[str]:
    return _kasten(
        "UI — UX FLOWS",
        [
            "Flow 1: SAI Login → Dashboard → Chains → Coins → Charts",
            "Flow 2: LOCK vereinen (25%) → Cell Cloud → Zellen mieten → ewig",
            "Flow 3: Bridge out (SAI 0 → SAI 10) → 18 Paare handeln → Bridge in (bestätigt)",
            "Flow 4: Vermietung → Remieten → Revermiete (max. 4 Stufen)",
        ],
    )


def ansicht(name: str) -> list[str]:
    if name not in ANSICHTEN:
        raise ValueError(f"unbekannte Ansicht {name!r} — verfügbar: {ANSICHTEN}")
    return globals()[name]()


def alle_ansichten() -> str:
    teile: list[str] = []
    for name in ANSICHTEN:
        teile.extend(ansicht(name))
        teile.append("")
    return "\n".join(teile)
