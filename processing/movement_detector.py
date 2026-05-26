"""Herramientas para análisis de movimiento."""

from __future__ import annotations

from shared.shared_data import CameraEvent, EventType


class MovementDetector:
    """Contiene reglas simples para clasificar actividad deportiva."""

    HIGH_PLAYER_THRESHOLD = 8

    def is_alert(self, event: CameraEvent) -> bool:
        """Devuelve True cuando un evento debe activar una alerta de alta actividad."""
        return (
            event.event_type == EventType.HIGH_ACTIVITY
            or event.players_detected >= self.HIGH_PLAYER_THRESHOLD
        )

    def describe_analysis(self, event: CameraEvent) -> str:
        """Describe el resultado del procesamiento para el sistema de logs."""
        if self.is_alert(event):
            return (
                f"ALERTA: Alta actividad en Cámara {event.camera_id} "
                f"con {event.players_detected} jugadores."
            )

        if event.movement_detected:
            return f"Movimiento confirmado en Cámara {event.camera_id}."

        return f"Sin movimiento relevante en Cámara {event.camera_id}."
