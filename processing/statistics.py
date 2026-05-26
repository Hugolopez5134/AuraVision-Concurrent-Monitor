"""Estadísticas seguras para hilos en la simulación de monitoreo."""

from __future__ import annotations

import threading
from dataclasses import dataclass, field

from shared.shared_data import CameraEvent


@dataclass
class StatisticsSnapshot:
    """Instantánea de estadísticas devuelta a otros módulos después de actualizar."""

    total_events: int
    total_movements_detected: int
    total_players_detected: int
    active_cameras: int
    processed_events: int
    alerts_triggered: int
    average_players_per_event: float


@dataclass
class StatisticsManager:
    """Almacena contadores actualizados por múltiples hilos trabajadores."""

    lock: threading.Lock
    total_events: int = 0
    total_movements_detected: int = 0
    total_players_detected: int = 0
    processed_events: int = 0
    alerts_triggered: int = 0
    active_camera_ids: set[int] = field(default_factory=set)

    def update(self, event: CameraEvent, alert_triggered: bool) -> StatisticsSnapshot:
        """Actualiza contadores compartidos en una sección crítica protegida por Lock."""
        with self.lock:
            self.total_events += 1
            self.processed_events += 1
            self.total_players_detected += event.players_detected
            self.active_camera_ids.add(event.camera_id)

            if event.movement_detected:
                self.total_movements_detected += 1

            if alert_triggered:
                self.alerts_triggered += 1

            return self.snapshot_unlocked()

    def snapshot(self) -> StatisticsSnapshot:
        """Devuelve las estadísticas actuales de forma segura."""
        with self.lock:
            return self.snapshot_unlocked()

    def snapshot_unlocked(self) -> StatisticsSnapshot:
        """Construye una instantánea. El llamador ya debe tener el lock."""
        average_players = (
            self.total_players_detected / self.total_events
            if self.total_events
            else 0.0
        )

        return StatisticsSnapshot(
            total_events=self.total_events,
            total_movements_detected=self.total_movements_detected,
            total_players_detected=self.total_players_detected,
            active_cameras=len(self.active_camera_ids),
            processed_events=self.processed_events,
            alerts_triggered=self.alerts_triggered,
            average_players_per_event=average_players,
        )

    def format_summary(self) -> str:
        """Devuelve un resumen final legible de estadísticas."""
        snapshot = self.snapshot()
        return (
            "Estadísticas finales | "
            f"eventos={snapshot.total_events}, "
            f"procesados={snapshot.processed_events}, "
            f"movimientos={snapshot.total_movements_detected}, "
            f"jugadores={snapshot.total_players_detected}, "
            f"camaras_activas={snapshot.active_cameras}, "
            f"alertas={snapshot.alerts_triggered}, "
            f"prom_jugadores={snapshot.average_players_per_event:.2f}"
        )
