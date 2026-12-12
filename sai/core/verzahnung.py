"""Verzahnung — jeder einzelne MD-Abschnitt zitiert sich (Id + Hash) und updated sich.

Satzgetreu: „Jeden einzelnen Abschnitt in MDs so kodieren, dass er sich zitiert
mit updaten, ohne dass etwas zerstört wird — wie der Code: wenn der Code etwas
updated, updatet er auch die MD-Dateien, durch verschränkte Verzahnung nur an
den jeweiligen Stellen, also intelligent zueinander."

  · Abschnitt = von einer Überschrift (# .. ######) bis zur nächsten Überschrift
  · Id = "s-" + sha256(datei#titel#nr)[:12] — nr = Vorkommen des Titels in der Datei
    (stabil über Inhalt-Updates UND Einfügungen hinweg: ein neuer Abschnitt
    verschiebt die Ids keiner anderen Sektion, nichts rutscht, nichts zerstört)
  · Hash = sha256 über den exakten Abschnittstext — jede Änderung sichtbar
  · UPDATE NUR AN DER EXAKTEN STELLE: Inhalt wird NIE verändert (nichts zerstört);
    nur der Registry-Eintrag des betroffenen Abschnitts wird aktualisiert
    (Erhaltungsheilung: Form bleibt, der Vermerk heilt).
  · Entfernte Abschnitte bleiben als Eintrag mit status "entfernt" (nichts gelöscht).
  · Zitat: zitier(datei, id) — ein Abschnitt zitiert sich über Id + Hash;
    Abschnitte können sich gegenseitig über ihre Ids zitieren (verschränkt).
"""

import hashlib
import json
import os

MAX_DATEIEN = 4096
VERZEICHNIS = "verzahnung"
AUSGESCHLOSSEN = (".git", "__pycache__", VERZEICHNIS, "historie", ".venv", "node_modules")

STATUS_AKTIV = "aktiv"
STATUS_AKTUALISIERT = "aktualisiert"
STATUS_ENTFERNT = "entfernt"


def _sha(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def abschnitte(text: str) -> list[dict]:
    """MD-Text in Abschnitte zerlegen (Überschrift bis nächste Überschrift)."""
    ergebnis: list[dict] = []
    aktuell: dict | None = None
    zeilen: list[str] = []
    for nr, zeile in enumerate(text.splitlines(), start=1):
        if zeile.startswith("#") and zeile.lstrip("#").startswith(" "):
            if aktuell is not None:
                aktuell["text"] = "\n".join(zeilen)
                aktuell["hash"] = _sha(aktuell["text"])
                ergebnis.append(aktuell)
            aktuell = {"titel": zeile.strip(), "ebene": len(zeile) - len(zeile.lstrip("#")), "zeile": nr}
            zeilen = [zeile]
        elif aktuell is not None:
            zeilen.append(zeile)
    if aktuell is not None:
        aktuell["text"] = "\n".join(zeilen)
        aktuell["hash"] = _sha(aktuell["text"])
        ergebnis.append(aktuell)
    return ergebnis


def _md_dateien(wurzel: str) -> list[str]:
    gefunden: list[str] = []
    for basis, ordner, namen in os.walk(wurzel):
        ordner[:] = [o for o in ordner if o not in AUSGESCHLOSSEN]
        for name in sorted(namen):
            if name.endswith(".md"):
                gefunden.append(os.path.relpath(os.path.join(basis, name), wurzel).replace(os.sep, "/"))
                if len(gefunden) >= MAX_DATEIEN:
                    return gefunden
    return gefunden


class Verzahnung:
    """Die verschränkte Verzahnung aller MD-Abschnitte — Registry statt Eingriff."""

    def __init__(self, wurzel: str = ".") -> None:
        self.wurzel = wurzel
        self.verzeichnis = os.path.join(wurzel, VERZEICHNIS)
        self.index_pfad = os.path.join(self.verzeichnis, "INDEX.json")
        self.registry: dict[str, dict[str, dict]] = {}

    def lade(self) -> dict[str, dict[str, dict]]:
        if os.path.exists(self.index_pfad):
            with open(self.index_pfad, encoding="utf-8") as d:
                self.registry = json.load(d)
        else:
            self.registry = {}
        return self.registry

    def _speichere(self) -> None:
        os.makedirs(self.verzeichnis, exist_ok=True)
        with open(self.index_pfad, "w", encoding="utf-8") as d:
            json.dump(self.registry, d, ensure_ascii=False, indent=1, sort_keys=True)

    def verzahne(self) -> dict:
        """Jeden Abschnitt registrieren — Updates NUR an der exakten Stelle der Registry."""
        self.lade()
        neu = aktualisiert = unveraendert = entfernt = 0
        datei_liste = _md_dateien(self.wurzel)
        for datei in datei_liste:
            with open(os.path.join(self.wurzel, datei), encoding="utf-8") as d:
                text = d.read()
            eintraege = self.registry.setdefault(datei, {})
            gesehen = set()
            vorkommen: dict[str, int] = {}
            for abschnitt in abschnitte(text):
                vorkommen[abschnitt["titel"]] = vorkommen.get(abschnitt["titel"], 0) + 1
                nr = vorkommen[abschnitt["titel"]]
                sid = "s-" + hashlib.sha256(f"{datei}#{abschnitt['titel']}#{nr}".encode("utf-8")).hexdigest()[:12]
                gesehen.add(sid)
                eintrag = eintraege.get(sid)
                if eintrag is None:
                    eintraege[sid] = {
                        "titel": abschnitt["titel"],
                        "ebene": abschnitt["ebene"],
                        "zeile": abschnitt["zeile"],
                        "hash": abschnitt["hash"],
                        "status": STATUS_AKTIV,
                        "updates": 0,
                    }
                    neu += 1
                elif eintrag["hash"] != abschnitt["hash"]:
                    eintrag["titel"] = abschnitt["titel"]
                    eintrag["zeile"] = abschnitt["zeile"]
                    eintrag["hash"] = abschnitt["hash"]
                    eintrag["status"] = STATUS_AKTUALISIERT
                    eintrag["updates"] = eintrag.get("updates", 0) + 1
                    aktualisiert += 1
                else:
                    eintrag["status"] = STATUS_AKTIV
                    unveraendert += 1
            for sid, eintrag in eintraege.items():
                if sid not in gesehen and eintrag["status"] != STATUS_ENTFERNT:
                    eintrag["status"] = STATUS_ENTFERNT
                    entfernt += 1
        self._speichere()
        return {
            "neu": neu,
            "aktualisiert": aktualisiert,
            "unveraendert": unveraendert,
            "entfernt": entfernt,
            "dateien": len(datei_liste),
        }

    def zitier(self, datei: str, sid: str) -> str:
        """Ein Abschnitt zitiert sich: Titel + Id + Hash (verschränkt, verlässlich)."""
        eintrag = self.registry.get(datei, {}).get(sid)
        if eintrag is None:
            raise KeyError(f"Abschnitt {sid} in {datei} ist nicht verzahnt")
        return f'{eintrag["titel"]} [{sid} · {eintrag["hash"][:12]}…] ({datei}:{eintrag["zeile"]})'

    def suche(self, begriff: str) -> list[tuple[str, str, dict]]:
        treffer = []
        for datei, eintraege in sorted(self.registry.items()):
            for sid, eintrag in sorted(eintraege.items()):
                if begriff.lower() in eintrag["titel"].lower():
                    treffer.append((datei, sid, eintrag))
        return treffer

    def netz(self) -> dict:
        """Verzahnungs-Netz: jeder Abschnitt zitiert ZWEI andere - deterministisch,
        ohne Eingriff in Dateien (Registry-Update statt Eingriff, nichts zerstoert):
          Partner A = naechster Abschnitt in derselben Datei (zirkulaer)
          Partner B = erster Abschnitt der naechsten Datei (zirkulaer, sortierte Liste)
        Gebunden: MAX_DATEIEN Dateien, Kanten nur in der Registry, idempotent."""
        self.lade()
        datei_liste = _md_dateien(self.wurzel)
        kanten: dict[str, list[str]] = {}
        for di, datei in enumerate(datei_liste):
            sids = [
                sid
                for sid, eintrag in sorted(self.registry.get(datei, {}).items())
                if eintrag["status"] != STATUS_ENTFERNT
            ]
            for ai, sid in enumerate(sids):
                zitate = []
                if sids:
                    partner_a = sids[(ai + 1) % len(sids)]
                    if partner_a != sid:
                        zitate.append(f"{datei}#{partner_a}")
                naechste = datei_liste[(di + 1) % len(datei_liste)]
                for bsid, beintrag in sorted(self.registry.get(naechste, {}).items()):
                    if beintrag["status"] != STATUS_ENTFERNT and f"{naechste}#{bsid}" != f"{datei}#{sid}":
                        zitate.append(f"{naechste}#{bsid}")
                        break
                zitate = list(dict.fromkeys(zitate))
                if zitate:
                    kanten[f"{datei}#{sid}"] = zitate
        self.netz_kanten = kanten
        return {"knoten": len(kanten), "kanten": sum(len(z) for z in kanten.values())}

    def zitat_netz(self, datei: str, sid: str) -> list[str]:
        """Die Netz-Zitate eines Abschnitts: er zitiert seine Partner (verschränkt,
        verlaesslich) - netz() muss vorher gelaufen sein."""
        kanten = getattr(self, "netz_kanten", None)
        if kanten is None:
            self.netz()
            kanten = self.netz_kanten
        return [self.zitier(*schluessel.split("#", 1)) for schluessel in kanten.get(f"{datei}#{sid}", [])]

    def pruefe(self) -> list[str]:
        """Abgleich Registry ↔ Datei-Gegenwart: welche Abschnitte weichen ab."""
        abweichungen: list[str] = []
        self.lade()
        for datei in _md_dateien(self.wurzel):
            with open(os.path.join(self.wurzel, datei), encoding="utf-8") as d:
                text = d.read()
            hashes = {a["hash"] for a in abschnitte(text)}
            for sid, eintrag in self.registry.get(datei, {}).items():
                if eintrag["status"] == STATUS_ENTFERNT:
                    continue
                if eintrag["hash"] not in hashes:
                    abweichungen.append(f"{datei} {sid} ({eintrag['titel']}): Datei-Gegenwart ≠ Verzahnung")
        return abweichungen
