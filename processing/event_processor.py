"""Lógica de procesamiento concurrente de eventos."""

from __future__ import annotations

import random
import time
from collections.abc import Callable
from queue import Queue

from processing.movement_detector import MovementDetector
from processing.statistics import StatisticsManager
from shared.shared_data import CameraEvent, EventPriority


class EventProcessor:
    """Procesa eventos de cámara enviados a un ThreadPoolExecutor."""

    def __init__(
        self,
        statistics: StatisticsManager,
        log_queue: Queue[str],
    ) -> None:
        self.statistics = statistics
        self.log_queue = log_queue
        self.detector = MovementDetector()

    def process(self, event: CameraEvent, mark_done: Callable[[], None]) -> None:
        """Analiza un evento y actualiza estadísticas compartidas de forma segura."""
        try:
            self._simulate_processing_delay(event)
            alert_triggered = self.detector.is_alert(event)
            analysis_message = self.detector.describe_analysis(event)
            snapshot = self.statistics.update(event, alert_triggered)

            self.log_queue.put(analysis_message)
            self.log_queue.put(
                "Estadísticas actualizadas | "
                f"procesados={snapshot.processed_events} "
                f"movimientos={snapshot.total_movements_detected} "
                f"jugadores={snapshot.total_players_detected}"
            )
        finally:
            mark_done()

    def _simulate_processing_delay(self, event: CameraEvent) -> None:
        """Los eventos de prioridad alta se procesan con menor retraso simulado."""
        if event.priority == EventPriority.HIGH:
            time.sleep(random.uniform(0.05, 0.18))
        else:
            time.sleep(random.uniform(0.15, 0.45))
