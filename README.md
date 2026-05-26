````md
# ⚽ AuraVision Concurrent Monitor

> Real-time sports camera monitoring simulator using Python concurrency and multithreading.  
> Simulador de monitoreo deportivo en tiempo real utilizando concurrencia y multihilos en Python.

---

## 📌 Overview | Descripción

### 🇺🇸 English

AuraVision Concurrent Monitor is a real-time sports camera monitoring simulator built with Python concurrency.  
The system simulates multiple sports cameras generating events simultaneously while worker threads process those events concurrently.

This project was designed as an educational and GitHub-ready example of how to combine:

- `threading`
- `ThreadPoolExecutor`
- `Queue`
- `Lock`
- `Event`
- `Semaphore`

inside a clean and modular software architecture.

---

### 🇲🇽 Español

AuraVision Concurrent Monitor es un simulador de monitoreo deportivo en tiempo real construido con programación concurrente en Python.

El sistema simula múltiples cámaras deportivas generando eventos al mismo tiempo mientras varios hilos procesan esos eventos de forma concurrente.

El proyecto fue diseñado como un ejemplo educativo y profesional para GitHub sobre cómo combinar:

- `threading`
- `ThreadPoolExecutor`
- `Queue`
- `Lock`
- `Event`
- `Semaphore`

dentro de una arquitectura modular limpia y escalable.

---

# 🚀 Features | Características

| 🇺🇸 English | 🇲🇽 Español |
|---|---|
| Multi-camera sports monitoring simulation | Simulación de monitoreo deportivo con múltiples cámaras |
| Independent thread per camera | Un hilo independiente por cámara |
| Thread-safe communication using Queue | Comunicación segura usando Queue |
| Concurrent processing with ThreadPoolExecutor | Procesamiento concurrente con ThreadPoolExecutor |
| Shared statistics protected with Lock | Estadísticas protegidas con Lock |
| Dedicated logger thread | Hilo dedicado para logs |
| Graceful shutdown using Event | Cierre seguro utilizando Event |
| Camera access control with Semaphore | Control de acceso con Semaphore |
| Colored terminal logs | Logs coloreados en terminal |
| Real-time activity alerts | Alertas en tiempo real |
| Performance statistics | Estadísticas de rendimiento |

---

# 🛠 Technologies Used | Tecnologías Utilizadas

```txt
Python 3.10+
threading
concurrent.futures.ThreadPoolExecutor
queue.Queue
threading.Lock
threading.Event
threading.Semaphore
logging
colorama
````

---

# 🏗 Project Architecture | Arquitectura del Proyecto

```txt
AuraVision-Concurrent-Monitor/
│
├── main.py
├── requirements.txt
├── README.md
│
├── cameras/
│   ├── __init__.py
│   ├── camera_simulator.py
│   └── camera_manager.py
│
├── processing/
│   ├── __init__.py
│   ├── event_processor.py
│   ├── statistics.py
│   └── movement_detector.py
│
├── logs/
│   ├── __init__.py
│   └── logger.py
│
├── shared/
│   ├── __init__.py
│   ├── shared_data.py
│   └── synchronization.py
│
└── utils/
    ├── __init__.py
    └── helpers.py
```

---

# ⚙️ How It Works | Cómo Funciona

### 🇺🇸 English

The system follows a **Producer-Consumer Architecture**:

1. Camera threads simulate sports cameras.
2. Each camera generates random monitoring events.
3. Events are pushed into a shared `Queue`.
4. The main system consumes events from the queue.
5. `ThreadPoolExecutor` distributes tasks across worker threads.
6. Workers analyze movement and player activity.
7. Shared statistics are updated safely using `Lock`.
8. A logger thread writes activity logs to console and file.

---

### 🇲🇽 Español

El sistema sigue una arquitectura **Productor-Consumidor**:

1. Los hilos de cámaras simulan cámaras deportivas.
2. Cada cámara genera eventos aleatorios.
3. Los eventos son enviados a una `Queue` compartida.
4. El sistema principal consume eventos desde la cola.
5. `ThreadPoolExecutor` distribuye tareas entre workers.
6. Los workers analizan movimiento y actividad.
7. Las estadísticas se actualizan de forma segura usando `Lock`.
8. Un hilo logger guarda actividad en consola y archivo.

---

# 🧠 Concurrency Concepts | Conceptos de Concurrencia

| Component            | Purpose                            |
| -------------------- | ---------------------------------- |
| `threading.Thread`   | Independent camera simulation      |
| `Queue`              | Safe communication between threads |
| `ThreadPoolExecutor` | Concurrent event processing        |
| `Lock`               | Protect shared statistics          |
| `Event`              | Coordinate graceful shutdown       |
| `Semaphore`          | Limit simultaneous camera access   |

---

# 📦 Event Example | Ejemplo de Evento

```python
{
    "camera_id": 2,
    "timestamp": "12:30:01",
    "movement_detected": True,
    "players_detected": 5,
    "event_type": "MOVEMENT",
    "priority": "HIGH"
}
```

---

# 💻 Installation | Instalación

## 1️⃣ Create virtual environment | Crear entorno virtual

```bash
python -m venv .venv
```

### Windows

```bash
.venv\Scripts\activate
```

### macOS / Linux

```bash
source .venv/bin/activate
```

---

## 2️⃣ Install dependencies | Instalar dependencias

```bash
pip install -r requirements.txt
```

---

# ▶️ Run The Project | Ejecutar el Proyecto

```bash
python main.py
```

The simulation runs for 30 seconds by default.
La simulación se ejecuta durante 30 segundos por defecto.

You can stop it anytime using:

```bash
Ctrl + C
```

---

# 📊 Example Output | Ejemplo de Salida

```txt
[12:01:02] Camera 1 detected movement with 4 players
[12:01:03] Camera 3 is idle
[12:01:04] ALERT: High activity on Camera 2 with 9 players
[12:01:05] Stats updated | processed=12 movements=7 players=34
```

---

# 📈 Statistics Tracked | Estadísticas Monitoreadas

* Total generated events
* Total movement detections
* Total players detected
* Active cameras
* Processed events
* High activity alerts
* Average players per event

---

# 🎓 Educational Purpose | Propósito Educativo

### 🇺🇸 English

This project was created for a Concurrent and Parallel Programming course in Python.

Its purpose is to demonstrate how a real-time monitoring system can be modeled using:

* multiple threads,
* synchronization primitives,
* shared queues,
* concurrent workers,
* and modular architecture.

---

### 🇲🇽 Español

Este proyecto fue desarrollado para una materia de Programación Concurrente y Paralela en Python.

Su propósito es demostrar cómo modelar un sistema de monitoreo en tiempo real utilizando:

* múltiples hilos,
* sincronización,
* colas compartidas,
* workers concurrentes,
* y arquitectura modular.

---

# ⚽ Why This Project? | ¿Por Qué Este Proyecto?

Sports monitoring is a practical scenario where concurrency makes sense.

In real stadiums or training facilities, multiple cameras generate information simultaneously.
Even though this project simulates the camera data instead of using real computer vision, the architecture represents a realistic event-driven monitoring system.

---

El monitoreo deportivo es un escenario práctico donde la concurrencia tiene mucho sentido.

En estadios o centros de entrenamiento reales, múltiples cámaras generan información al mismo tiempo.
Aunque este proyecto simula los datos en lugar de usar visión por computadora real, la arquitectura representa un sistema realista basado en eventos.

---

# 👨‍💻 Author | Autor

**Victor Hugo Lopez Martin**
Project developed for:

* Programación III
* Programación Concurrente y Paralela

```
```
