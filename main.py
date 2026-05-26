"""Punto de entrada de AuraVision Concurrent Monitor."""

from __future__ import annotations

import time
from concurrent.futures import ThreadPoolExecutor
from queue import Empty

from cameras.camera_manager import CameraManager
from logs.logger import ActivityLogger
from processing.event_processor import EventProcessor
from processing.statistics import StatisticsManager
from shared.shared_data import SimulationConfig
from shared.synchronization import SharedResources


def run_simulation(config: SimulationConfig) -> None:
    """Ejecuta la simulación hasta que termine el tiempo o se use Ctrl+C."""
    resources = SharedResources()
    statistics = StatisticsManager(resources.stats_lock)
    logger = ActivityLogger(resources.log_queue, resources.stop_event)
    processor = EventProcessor(statistics, resources.log_queue)
    camera_manager = CameraManager(
        camera_count=config.camera_count,
        event_queue=resources.event_queue,
        log_queue=resources.log_queue,
        stop_event=resources.stop_event,
        camera_semaphore=resources.camera_semaphore,
        interval_range=config.camera_interval_range,
    )

    logger.start()
    camera_manager.start_all()

    resources.log_queue.put(
        f"Sistema iniciado con {config.camera_count} cámaras y "
        f"{config.worker_count} hilos trabajadores de procesamiento."
    )

    start_time = time.perf_counter()

    with ThreadPoolExecutor(
        max_workers=config.worker_count,
        thread_name_prefix="event-worker",
    ) as executor:
        try:
            while not resources.stop_event.is_set() or not resources.event_queue.empty():
                if (
                    not resources.stop_event.is_set()
                    and time.perf_counter() - start_time >= config.duration_seconds
                ):
                    resources.log_queue.put("Tiempo de simulación completado. Deteniendo sistema...")
                    resources.stop_event.set()
                    camera_manager.stop_all()

                try:
                    event = resources.event_queue.get(timeout=0.25)
                except Empty:
                    continue

                executor.submit(processor.process, event, resources.event_queue.task_done)

        except KeyboardInterrupt:
            resources.log_queue.put("Interrupción de teclado recibida. Cerrando de forma ordenada...")
            resources.stop_event.set()
            camera_manager.stop_all()
            while not resources.event_queue.empty():
                try:
                    event = resources.event_queue.get_nowait()
                except Empty:
                    break
                executor.submit(processor.process, event, resources.event_queue.task_done)
        finally:
            resources.event_queue.join()

    camera_manager.stop_all()
    resources.log_queue.put(statistics.format_summary())
    logger.stop()


if __name__ == "__main__":
    simulation_config = SimulationConfig(
        camera_count=5,
        worker_count=4,
        duration_seconds=30,
        camera_interval_range=(0.4, 1.4),
    )
    run_simulation(simulation_config)
