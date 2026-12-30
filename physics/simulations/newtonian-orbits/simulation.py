"""Velocity-Verlet circular test-particle orbit in consistent normalized units."""
import math


def orbit(mu, radius, dt, steps):
    if not all(math.isfinite(v) and v > 0 for v in (mu, radius, dt)):
        raise ValueError("positive finite parameters required")
    if type(steps) is not int or steps < 0:
        raise ValueError("nonnegative integer steps required")
    period = 2 * math.pi * math.sqrt(radius**3 / mu)
    if dt > period / 50:
        raise ValueError("resolve the nominal period with at least 50 steps")
    x, y, vx, vy = radius, 0.0, 0.0, math.sqrt(mu/radius)

    def acceleration(x, y):
        r = math.hypot(x, y)
        if r <= radius * 1e-6 or not math.isfinite(r):
            raise ValueError("singular or nonfinite trajectory")
        return -mu*x/r**3, -mu*y/r**3

    ax, ay = acceleration(x, y)
    for i in range(steps + 1):
        energy = (vx*vx + vy*vy)/2 - mu/math.hypot(x, y)
        yield i*dt, x, y, vx, vy, energy
        if i == steps:
            break
        x, y = x + vx*dt + ax*dt*dt/2, y + vy*dt + ay*dt*dt/2
        nx, ny = acceleration(x, y)
        vx, vy = vx + (ax+nx)*dt/2, vy + (ay+ny)*dt/2
        ax, ay = nx, ny


if __name__ == "__main__":
    print("time,x,y,vx,vy,specific_energy")
    for row in orbit(1, 1, 2*math.pi/400, 400):
        print(*row, sep=",")
