"""Administración del ciclo de vida de los hilos de cámara."""

from __future__ import annotations

import threading
from queue import Queue

from cameras.camera_simulator import CameraSimulator
from shared.shared_data import CameraEvent


class CameraManager:
    """Crea, inicia y detiene todos los hilos simuladores de cámara."""

    def __init__(
        self,
        camera_count: int,
        event_queue: Queue[CameraEvent],
        log_queue: Queue[str],
        stop_event: threading.Event,
        camera_semaphore: threading.Semaphore,
        interval_range: tuple[float, float],
    ) -> None:
        self.camera_count = camera_count
        self.event_queue = event_queue
        self.log_queue = log_queue
        self.stop_event = stop_event
        self.camera_semaphore = camera_semaphore
        self.interval_range = interval_range
        self.threads: list[threading.Thread] = []

    def start_all(self) -> None:
        """Inicia un hilo por cada cámara simulada."""
        for camera_id in range(1, self.camera_count + 1):
            camera = CameraSimulator(
                camera_id=camera_id,
                event_queue=self.event_queue,
                log_queue=self.log_queue,
                stop_event=self.stop_event,
                camera_semaphore=self.camera_semaphore,
                interval_range=self.interval_range,
            )

            thread = threading.Thread(
                target=camera.run,
                name=f"camera-{camera_id}",
                daemon=False,
            )
            self.threads.append(thread)
            thread.start()

    def stop_all(self) -> None:
        """Señala a todos los hilos de cámara que deben detenerse y los espera."""
        self.stop_event.set()
        for thread in self.threads:
            thread.join(timeout=2.0)
