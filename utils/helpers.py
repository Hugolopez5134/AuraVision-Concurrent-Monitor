"""Funciones pequeñas de utilidad compartidas en el proyecto."""

from __future__ import annotations

import random
from datetime import datetime


def current_timestamp() -> str:
    """Devuelve la hora actual en formato HH:MM:SS."""
    return datetime.now().strftime("%H:%M:%S")


def random_interval(min_seconds: float, max_seconds: float) -> float:
    """Devuelve un intervalo aleatorio entre los límites configurados."""
    return random.uniform(min_seconds, max_seconds)
