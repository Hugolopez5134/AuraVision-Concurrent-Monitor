"""Simulación de eventos de cámaras deportivas."""

from __future__ import annotations

import random
import threading
import time
from queue import Queue

from shared.shared_data import CameraEvent, EventPriority, EventType
from utils.helpers import current_timestamp, random_interval


class CameraSimulator:
    """Simula una cámara deportiva que produce eventos de monitoreo continuamente."""

    def __init__(
        self,
        camera_id: int,
        event_queue: Queue[CameraEvent],
        log_queue: Queue[str],
        stop_event: threading.Event,
        camera_semaphore: threading.Semaphore,
        interval_range: tuple[float, float],
    ) -> None:
        self.camera_id = camera_id
        self.event_queue = event_queue
        self.log_queue = log_queue
        self.stop_event = stop_event
        self.camera_semaphore = camera_semaphore
        self.interval_range = interval_range

    def run(self) -> None:
        """Ciclo principal de cámara ejecutado por un hilo dedicado."""
        self.log_queue.put(f"Cámara {self.camera_id} en línea.")

        while not self.stop_event.is_set():
            self.camera_semaphore.acquire()
            try:
                event = self._generate_event()
                self.event_queue.put(event)
                self.log_queue.put(self._describe_event(event))
            finally:
                self.camera_semaphore.release()

            time.sleep(random_interval(*self.interval_range))

        self.log_queue.put(f"Cámara {self.camera_id} detenida.")

    def _generate_event(self) -> CameraEvent:
        """Crea un evento aleatorio que representa una observación de cámara."""
        movement_detected = random.random() < 0.65

        if movement_detected:
            players_detected = random.randint(1, 10)
            event_type = (
                EventType.HIGH_ACTIVITY
                if players_detected >= 8
                else EventType.MOVEMENT
            )
        else:
            players_detected = random.choice([0, 0, 1, 2])
            event_type = EventType.IDLE if players_detected == 0 else EventType.PLAYER_DETECTION

        priority = (
            EventPriority.HIGH
            if event_type == EventType.HIGH_ACTIVITY
            else EventPriority.NORMAL
        )

        return CameraEvent(
            camera_id=self.camera_id,
            timestamp=current_timestamp(),
            movement_detected=movement_detected,
            players_detected=players_detected,
            event_type=event_type,
            priority=priority,
        )

    def _describe_event(self, event: CameraEvent) -> str:
        """Devuelve una descripción breve y legible del evento para el logger."""
        if event.event_type == EventType.IDLE:
            return f"Cámara {self.camera_id} está inactiva."

        if event.event_type == EventType.HIGH_ACTIVITY:
            return (
                f"Cámara {self.camera_id} detectó alta actividad "
                f"con {event.players_detected} jugadores."
            )

        if event.event_type == EventType.PLAYER_DETECTION:
            return (
                f"Cámara {self.camera_id} detectó "
                f"{event.players_detected} jugadores sin movimiento."
            )

        return (
            f"Cámara {self.camera_id} detectó movimiento "
            f"con {event.players_detected} jugadores."
        )
