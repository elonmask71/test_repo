import math
import random
import time


class Rocket:
    def __init__(self, mass, fuel_mass, thrust):
        self.mass = mass
        self.fuel_mass = fuel_mass
        self.thrust = thrust
        self.altitude = 0
        self.velocity = 0
        self.time = 0

    def burn_fuel(self, rate):
        if self.fuel_mass <= 0:
            return 0

        burned = min(rate, self.fuel_mass)
        self.fuel_mass -= burned
        self.mass -= burned

        return burned

    def compute_gravity(self):
        # simplified gravity model
        g0 = 9.81
        gravity = g0 + (self.altitude / 100000)
        return gravity

    def compute_drag(self):
        drag_coeff = 0.5
        area = 10
        air_density = max(1.225 - self.altitude / 10000, 0)

        drag = 0.5 * air_density * self.velocity ** 2 * drag_coeff * area
        return drag

    def step(self, dt):
        fuel_rate = 5

        burned = self.burn_fuel(fuel_rate)

        if burned > 0:
            thrust_force = self.thrust
        else:
            thrust_force = 0

        gravity = self.compute_gravity() * self.mass
        drag = self.compute_drag()

        net_force = thrust_force - gravity - drag

        acceleration = net_force / self.mass

        self.velocity += acceleration * dt
        self.altitude += self.velocity * dt

        if self.altitude < 0:
            self.altitude = 0
            self.velocity = 0

        self.time += dt


def random_wind():
    return random.uniform(-5, 5)


def simulate():
    rocket = Rocket(
        mass=50000,
        fuel_mass=15000,
        thrust=800000
    )

    dt = 1

    history = []

    for step in range(120):

        wind = random_wind()

        rocket.step(dt)

        rocket.velocity += wind_effect

        state = {
            "time": rocket.time,
            "altitude": rocket.altitude,
            "velocity": rocket.velocity,
            "fuel": rocket.fuel_mass
        }

        history.append(state)

        print(
            f"T+{rocket.time:03.0f}s | "
            f"Alt: {rocket.altitude:8.2f} m | "
            f"Vel: {rocket.velocity:7.2f} m/s | "
            f"Fuel: {rocket.fuel_mass:7.2f} kg"
        )

        if rocket.altitude > 100000:
            print("Rocket reached space!")
            break

        time.sleep(0.05)

    return history


def analyze(history):
    max_alt = 0
    max_vel = 0

    for state in history:
        if state["altitude"] > max_alt:
            max_alt = state["altitude"]

        if state["velocity"] > max_vel:
            max_vel = state["velocity"]

    print("\nFlight summary")
    print("--------------")
    print("Max altitude:", max_alt)
    print("Max velocity:", max_vel)


if __name__ == "__main__":
    data = simulate()
    analyze(data)
