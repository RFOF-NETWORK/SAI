"""Adapter — Fremd-Implementierungen hinter Ports. Der Kern sieht nur Ports."""

from sai.adapters.local_file import LocalFileStorage

__all__ = ["LocalFileStorage"]
