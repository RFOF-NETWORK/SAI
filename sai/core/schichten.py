"""Schichten-Modell — EIGEN ⟷ FREMD (parallel, dual), Port dazwischen.

Siehe dual_abhaengigkeit/schichten_uebersicht.md und die fünf
schicht_*.md-Dateien: Jede Schicht hat eigen ⟷ fremd parallel.
  Schicht 1  Codesprachen      eigen: SAI              fremd: Python · Tact · Tolk · FunC · HTML · CSS
  Schicht 2  Funktionen        eigen: genesis…apy      fremd: ton_connect…crypto_sign
  Schicht 3  Login / Connect   eigen: SAI Login/Connect fremd: Telegram Login · TON Connect
  Schicht 4  KI                eigen: SAI (= eAI)      fremd: Cocoon (TON)
  Schicht 5  Erfinder/Urheber  eigen: dein Entwurf     fremd: fremde Urheber (universal-urheberrechtlich)
Regeln (satzgetreu):
  Der Kern importiert NUR Port, nie die Fremd-Seite direkt.
  Pro Eigen-Funktion ein Port. Pro Fremd-Funktion (Fremd-Eintrag) ein Adapter.
  Adapter pro Fremd-Seite. Kern unabhängig, Nutzung abhängig. Dual. Parallel.
  Heilung (Schicht 5): Ersetzungsheilung — falscher Urheber → weg → richtiger;
  ungeprüfte Namen bleiben als Platzhalter „→ nachpruefen" (Erhaltungsheilung).
"""

EIGEN = "eigen"
FREMD = "fremd"
DIREKT = "direkt"
NACHPRUEFEN = "→ nachpruefen"

MAX_EINTRAGE = 64
MAX_SCHICHT = 5
MIN_SCHICHT = 1


class Schicht:
    """Eine Schicht: eigen ⟷ fremd, Port dazwischen, Adapter pro Eintrag."""

    def __init__(self, nummer: int, name: str, port: str, beschreibung: str = "") -> None:
        self.nummer = nummer
        self.name = name
        self.port = port
        self.beschreibung = beschreibung
        self.nacharbeiten = False
        self._eigen: dict[str, str] = {}
        self._fremd: dict[str, tuple[str, str]] = {}

    @property
    def eigen(self) -> tuple[str, ...]:
        return tuple(sorted(self._eigen))

    @property
    def fremd(self) -> tuple[str, ...]:
        return tuple(sorted(self._fremd))

    def voll(self) -> bool:
        return bool(self._eigen) and bool(self._fremd)

    def registriere(self, seite: str, name: str, adapter: str = "", urheber: str = "") -> bool:
        """Eintrag nachtragen (idempotent, gebunden) — Nacharbeiten bleibt möglich."""
        if not name or len(name) > 128:
            return False
        ziel = self._eigen if seite == EIGEN else self._fremd
        if len(ziel) >= MAX_EINTRAGE:
            return False
        if seite == EIGEN:
            if name in self._eigen:
                return False
            self._eigen[name] = adapter or DIREKT
            return True
        if name in self._fremd:
            return False
        self._fremd[name] = (adapter, urheber or NACHPRUEFEN)
        return True

    def adapter_fuer(self, name: str) -> str:
        if name in self._eigen:
            return self._eigen[name]
        eintrag = self._fremd.get(name)
        return eintrag[0] if eintrag else ""

    def durchreiche(self, name: str) -> tuple[str, str] | None:
        """Der EINZIGE legale Weg zur Fremd-Seite: über den Port, durch den Adapter."""
        adapter = self.adapter_fuer(name)
        if not adapter:
            return None
        return (self.port, adapter)

    def verletzungen(self) -> list[str]:
        fehler: list[str] = []
        if not self.port:
            fehler.append(f"Schicht {self.nummer} ({self.name}): Port fehlt")
        for name, (adapter, _urheber) in sorted(self._fremd.items()):
            if not adapter:
                fehler.append(f"Schicht {self.nummer} ({self.name}): FREMD '{name}' ohne Adapter")
        for name, adapter in sorted(self._eigen.items()):
            if not adapter:
                fehler.append(f"Schicht {self.nummer} ({self.name}): EIGEN '{name}' ohne Zugang")
        return fehler


def _schicht_1() -> Schicht:
    s = Schicht(1, "Codesprachen", "CodePort", "eigen: SAI · fremd: Python, Tact, Tolk, FunC, HTML, CSS")
    s.registriere(EIGEN, "SAI (Super Autonomous Intelligence)")
    for fremd_sprache, adapter in (
        ("Python", "PythonAdapter"),
        ("Tact", "TactAdapter"),
        ("Tolk", "TolkAdapter"),
        ("FunC", "FunCAdapter"),
        ("HTML", "HTMLAdapter"),
        ("CSS", "CSSAdapter"),
    ):
        s.registriere(FREMD, fremd_sprache, adapter)
    return s


def _schicht_2() -> Schicht:
    s = Schicht(2, "Funktionen", "FunktionsPort", "Pro Eigen-Funktion ein Port. Pro Fremd-Funktion ein Adapter.")
    for eigen_funktion in (
        "genesis_start()",
        "reward_engine()",
        "menge_engine()",
        "motor_dual()",
        "lock_manager()",
        "coin_regel()",
        "crossover_t_star()",
        "tonne()",
        "cloud_vermietung()",
        "charts_81()",
        "apy_anpassung()",
    ):
        s.registriere(EIGEN, eigen_funktion)
    for fremd_funktion, adapter in (
        ("ton_connect_session()", "TONConnectSessionAdapter"),
        ("telegram_auth()", "TelegramAuthAdapter"),
        ("contract_deploy()", "ContractDeployAdapter"),
        ("cocoon_inference()", "CocoonInferenceAdapter"),
        ("http_render()", "HttpRenderAdapter"),
        ("python_runtime()", "PythonRuntimeAdapter"),
        ("storage_api()", "StorageApiAdapter"),
        ("crypto_sign()", "CryptoSignAdapter"),
    ):
        s.registriere(FREMD, fremd_funktion, adapter)
    return s


def _schicht_3() -> Schicht:
    s = Schicht(3, "Login / Connect", "AuthPort / ConnectPort", "Kern kennt nur den Port. Fremde Anbieter austauschbar.")
    s.registriere(EIGEN, "SAI Login", "SAIAuthAdapter")
    s.registriere(EIGEN, "SAI Connect", "SAIConnectAdapter")
    s.registriere(FREMD, "Telegram Login", "TelegramAuthAdapter")
    s.registriere(FREMD, "TON Connect", "TONConnectAdapter")
    return s


def _schicht_4() -> Schicht:
    s = Schicht(4, "KI", "KIPort", "SAI = eAI, wenn richtig gemacht → SAI ist SAI.")
    s.registriere(EIGEN, "SAI (= eAI)", "SAIKIAdapter")
    s.registriere(FREMD, "Cocoon (TON)", "CocoonAdapter")
    return s


def _schicht_5() -> Schicht:
    s = Schicht(
        5,
        "Erfinder / Urheber",
        "UrheberPort",
        "Universal-urheberrechtlich: falscher Urheber → weg → richtiger (Ersetzungsheilung).",
    )
    for eigen_entwurf in (
        "SAI",
        "eAI (richtig gemacht = SAI)",
        "u = 10^-44",
        "9 Chains à 40° ≡ 360°",
        "Genesis 1u/Chain",
        "9u ≡ 1 Tonne",
        "Coin-Regel 8×12,5% = 100%",
        "LOCK 2×12,5% abwechselnd",
        "Dualer Motor R ⟷ M",
        "Crossover t*",
        "81 Charts (9+36+36)",
        "Cloud-Speicher-Vermietung",
        "Schichten-Modell eigen⟷fremd",
        "Heilung ≡ CI/CD-Pipeline",
    ):
        s.registriere(EIGEN, eigen_entwurf)
    for fremd_entwurf, urheber in (
        ("TON", "TON Foundation"),
        ("Telegram Login", "Telegram"),
        ("TON Connect", "TON Foundation"),
        ("Tact · Tolk · FunC", "TON-Core-Devs"),
        ("Cocoon", "TON-KI"),
        ("Python", "PSF / v. Rossum"),
        ("HTML · CSS", "W3C / Berners-Lee"),
        ("Blockchain-Grundlage", "Satoshi Nakamoto"),
    ):
        s.registriere(FREMD, fremd_entwurf, "UrheberVermerk", urheber)
    return s


def alle_schichten() -> tuple[Schicht, ...]:
    return (_schicht_1(), _schicht_2(), _schicht_3(), _schicht_4(), _schicht_5())


class SchichtenWerk:
    """Das ganze Modell: 5 Schichten, jede eigen ⟷ fremd, Port dazwischen, dual, parallel."""

    def __init__(self) -> None:
        self.schichten: dict[int, Schicht] = {s.nummer: s for s in alle_schichten()}

    def schicht(self, nummer: int) -> Schicht:
        if nummer not in self.schichten:
            raise KeyError(f"Schicht {nummer} existiert nicht (1..{MAX_SCHICHT})")
        return self.schichten[nummer]

    def registriere(self, nummer: int, seite: str, name: str, adapter: str = "", urheber: str = "") -> bool:
        if nummer not in self.schichten or seite not in (EIGEN, FREMD):
            return False
        return self.schichten[nummer].registriere(seite, name, adapter, urheber)

    def durchreiche(self, nummer: int, name: str) -> tuple[str, str] | None:
        if nummer not in self.schichten:
            return None
        return self.schichten[nummer].durchreiche(name)

    def nacharbeiten(self) -> tuple[int, ...]:
        return tuple(n for n in sorted(self.schichten) if not self.schichten[n].voll())

    def puls(self) -> dict:
        """Alle Schichten gleichzeitig prüfen — parallel, dual, in einem Durchlauf."""
        zustand = {n: (not s.verletzungen() and s.voll()) for n, s in self.schichten.items()}
        return {
            "heil": all(zustand.values()),
            "schichten": zustand,
            "verletzungen": [v for n in sorted(self.schichten) for v in self.schichten[n].verletzungen()],
        }

    def pruefe(self) -> list[str]:
        return [v for n in sorted(self.schichten) for v in self.schichten[n].verletzungen()]

    def uebersicht(self) -> str:
        kopf = "  Schicht              | EIGEN              | FREMD"
        linien = [kopf, "  " + "-" * (len(kopf) - 2)]
        for n in sorted(self.schichten):
            s = self.schichten[n]
            eigen_text = " · ".join(s.eigen)
            fremd_text = " · ".join(s.fremd)
            zeile = f"  {n}  {s.name:<18} | {eigen_text[:18]:<18} | {fremd_text[:18]}"
            linien.append(zeile)
            if not s.voll():
                linien.append("     ↑ nacharbeiten offen")
        linien.append("")
        linien.append("  Jede Schicht: Port dazwischen. Adapter pro Fremd-Seite.")
        linien.append("  Kern unabhängig. Nutzung abhängig. Dual. Parallel.")
        linien.append("  Kein 'nacharbeiten' mehr offen. Alle 5 Schichten gefüllt."
                      if not self.nacharbeiten() else "  Nacharbeiten offen: " + ", ".join(map(str, self.nacharbeiten())))
        return "\n".join(linien)

    def als_dict(self) -> dict:
        daten: dict = {}
        for n in sorted(self.schichten):
            s = self.schichten[n]
            daten[str(n)] = {
                "name": s.name,
                "port": s.port,
                "voll": s.voll(),
                "eigen": list(s.eigen),
                "fremd": list(s.fremd),
            }
        return daten
