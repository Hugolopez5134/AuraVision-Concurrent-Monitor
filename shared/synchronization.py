"""Creación centralizada de primitivas de sincronización."""

from __future__ import annotations

import threading
from dataclasses import dataclass, field
from queue import Queue

from shared.shared_data import CameraEvent


@dataclass
class SharedResources:
    """Agrupa los objetos compartidos usados por el sistema concurrente."""

    event_queue: Queue[CameraEvent] = field(default_factory=Queue)
    log_queue: Queue[str] = field(default_factory=Queue)
    stats_lock: threading.Lock = field(default_factory=threading.Lock)
    stop_event: threading.Event = field(default_factory=threading.Event)
    camera_semaphore: threading.Semaphore = field(
        default_factory=lambda: threading.Semaphore(3)
    )
