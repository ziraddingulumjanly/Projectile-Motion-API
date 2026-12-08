# Projectile Motion API

[![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![Pydantic](https://img.shields.io/badge/Pydantic-E92063?logo=pydantic&logoColor=white)](https://docs.pydantic.dev/)
[![FastAPI](https://img.shields.io/badge/FastAPI-009688?logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com/)

A physics-based project demonstrating how a simple Python application evolves from standalone functions to object-oriented programming, input validation with Pydantic, and a REST API with FastAPI. Each stage is implemented in a single, independent Python file.

## Physics

The calculator assumes constant gravity, no air resistance, and equal launch and landing elevations.

| Quantity | Formula | Unit |
| --- | --- | --- |
| Maximum height | $H = \frac{v_0^2 \sin^2\theta}{2g}$ | m |
| Horizontal range | $R = \frac{v_0^2 \sin(2\theta)}{g}$ | m |
| Flight time | $T = \frac{2v_0 \sin\theta}{g}$ | s |
| Horizontal velocity | $v_x = v_0 \cos\theta$ | m/s |
| Initial vertical velocity | $v_y = v_0 \sin\theta$ | m/s |

Here, $v_0$ is the initial speed, $\theta$ is the launch angle, and $g$ is gravitational acceleration (default: $9.81\,\mathrm{m/s^2}$). Angles are supplied in degrees and converted to radians internally.

## Project structure

```text
01_pure_functions.py  # Functions and type annotations
02_oop.py             # Classes and reusable methods
03_pydantic.py        # Input validation
04_fastapi.py         # REST API with GET and POST endpoints
```

## Getting started

```bash
python -m pip install "fastapi[standard]>=0.115.0" "pydantic>=2"
python -m uvicorn 04_fastapi:app --reload
```

Interactive API documentation: [localhost:8000/docs](http://127.0.0.1:8000/docs).

## API endpoints

| Method | Endpoint | Description |
| --- | --- | --- |
| GET | `/` | Welcome message |
| GET | `/calculate` | Calculate using query parameters |
| POST | `/calculate` | Calculate using a JSON body |

Example POST request body:

```json
{
  "velocity": 30,
  "angle": 45,
  "gravity": 9.81
}
```

Response:

```json
{
  "max_height": 22.94,
  "range": 91.74,
  "flight_time": 4.32,
  "horizontal_velocity": 21.21,
  "vertical_velocity": 21.21
}
```
