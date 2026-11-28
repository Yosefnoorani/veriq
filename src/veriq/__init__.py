"""Veriq: a neutral truth layer for AI-written quantum code."""

from .models import CheckResult, Report, Status
from .loader import load_circuit
from .runner import run_checks

__all__ = ["CheckResult", "Report", "Status", "load_circuit", "run_checks"]
__version__ = "0.1.2"


def _dist_version(name: str, fallback: str = "?") -> str:
    try:
        from importlib.metadata import version
        return version(name)
    except Exception:  # noqa: BLE001
        return fallback
