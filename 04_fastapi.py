import math
from typing import Annotated, Final

from fastapi import FastAPI, Query
from pydantic import BaseModel, Field

GRAVITY: Final[float] = 9.81


class ProjectileInput(BaseModel):
    """Validate the initial conditions of a projectile."""

    velocity: float = Field(gt=0, allow_inf_nan=False)
    angle: float = Field(ge=0, le=90)
    gravity: float = Field(default=GRAVITY, gt=0, allow_inf_nan=False)


class Projectile:
    def __init__(
        self,
        velocity: float,
        angle: float,
        gravity: float = GRAVITY
    ) -> None:
        self.velocity = velocity
        self.angle = angle
        self.gravity = gravity
        self.theta = math.radians(angle)

    def calculate_max_height(self) -> float:
        """Calculate maximum height in meters."""
        return (self.velocity**2 * math.sin(self.theta)**2) / (2 * self.gravity)

    def calculate_range(self) -> float:
        """Calculate horizontal range in meters."""
        return (self.velocity**2 * math.sin(2 * self.theta)) / self.gravity

    def calculate_flight_time(self) -> float:
        """Calculate total flight time in seconds."""
        return (2 * self.velocity * math.sin(self.theta)) / self.gravity

    def calculate_horizontal_velocity(self) -> float:
        """Calculate horizontal velocity in m/s."""
        return self.velocity * math.cos(self.theta)

    def calculate_vertical_velocity(self) -> float:
        """Calculate initial vertical velocity in m/s."""
        return self.velocity * math.sin(self.theta)

    def calculate_all(self) -> dict[str, float]:
        """Return all projectile motion calculations."""
        return {
            "max_height": round(self.calculate_max_height(), 2),
            "range": round(self.calculate_range(), 2),
            "flight_time": round(self.calculate_flight_time(), 2),
            "horizontal_velocity": round(self.calculate_horizontal_velocity(), 2),
            "vertical_velocity": round(self.calculate_vertical_velocity(), 2)
        }



app = FastAPI(title="Projectile Motion API", version="1.0.0")


@app.get("/")
def home() -> dict[str, str]:
    """Return a welcome message."""
    return {"message": "Welcome to the Projectile Motion API"}


@app.get("/calculate")
def calculate_get(
    data: Annotated[ProjectileInput, Query()]
) -> dict[str, float]:
    """Calculate projectile motion using URL query parameters."""
    projectile = Projectile(**data.model_dump())
    return projectile.calculate_all()


@app.post("/calculate")
def calculate_post(data: ProjectileInput) -> dict[str, float]:
    """Calculate projectile motion using a JSON request body."""
    projectile = Projectile(**data.model_dump())
    return projectile.calculate_all()
