"""Estructuras de datos compartidas usadas por el simulador."""

from __future__ import annotations

from dataclasses import asdict, dataclass
from enum import Enum


class EventType(str, Enum):
    """Categorías posibles de eventos de cámara deportiva."""

    MOVEMENT = "MOVIMIENTO"
    PLAYER_DETECTION = "DETECCION_JUGADORES"
    IDLE = "INACTIVA"
    HIGH_ACTIVITY = "ALTA_ACTIVIDAD"


class EventPriority(str, Enum):
    """Etiquetas simples de prioridad para los eventos generados."""

    NORMAL = "NORMAL"
    HIGH = "ALTA"


@dataclass(frozen=True)
class CameraEvent:
    """Representa un evento generado por una cámara deportiva simulada."""

    camera_id: int
    timestamp: str
    movement_detected: bool
    players_detected: int
    event_type: EventType
    priority: EventPriority

    def to_dict(self) -> dict[str, object]:
        """Devuelve una representación serializable como diccionario."""
        data = asdict(self)
        data["event_type"] = self.event_type.value
        data["priority"] = self.priority.value
        return data


@dataclass(frozen=True)
class SimulationConfig:
    """Configuración de ejecución para el simulador."""

    camera_count: int
    worker_count: int
    duration_seconds: int
    camera_interval_range: tuple[float, float]
