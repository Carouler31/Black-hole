
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Black Hole WOW — interview demo
Author: You (Esteban)

Run:
    python3 blackhole_wow.py
"""
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Circle
from matplotlib.animation import FuncAnimation  # , PillowWriter

np.random.seed(7)

WIDTH, HEIGHT = 6, 6
FPS = 30
DURATION_S = 12
BH_RADIUS = 0.12
G = 1.0
M = 1.0
C = 1.0
PHOTON_SPHERE = 1.5 * BH_RADIUS

N_PHOTONS = 120
PHOTON_SPEED = 1.0
SPAWN_X = -3.2
DESPAWN_X = 3.3
SPAWN_Y_RANGE = 2.9

DISK_INNER = 0.18
DISK_OUTER = 0.42
DISK_PARTS = 200

fig, ax = plt.subplots(figsize=(WIDTH, HEIGHT), dpi=110)
ax.set_xlim(-3.6, 3.6)
ax.set_ylim(-3.6, 3.6)
ax.set_aspect('equal')
ax.set_xticks([])
ax.set_yticks([])
ax.set_facecolor("black")

N_STARS = 600
stars_x = np.random.uniform(-3.6, 3.6, N_STARS)
stars_y = np.random.uniform(-3.6, 3.6, N_STARS)
stars_s = np.random.uniform(1, 14, N_STARS)
star_scatter = ax.scatter(stars_x, stars_y, s=stars_s, c=np.ones((N_STARS,3)), alpha=0.8)

bh = Circle((0, 0), BH_RADIUS, color="black", zorder=10)
ax.add_patch(bh)
ring = Circle((0, 0), 1.1 * PHOTON_SPHERE, fill=False, linewidth=1.0, edgecolor=(1,1,1,0.12))
ax.add_patch(ring)

theta = np.linspace(0, 2*np.pi, DISK_PARTS, endpoint=False)
radii = np.linspace(DISK_INNER, DISK_OUTER, 26)
disk_lines = []
for r in radii:
    intensity = 0.2 + 0.8 * (1 - (r - DISK_INNER) / (DISK_OUTER - DISK_INNER))
    for i in range(DISK_PARTS):
        ang1 = theta[i]
        ang2 = theta[(i+1) % DISK_PARTS]
        x1, y1 = r*np.cos(ang1), r*np.sin(ang1)
        x2, y2 = r*np.cos(ang2), r*np.sin(ang2)
        ln, = ax.plot([x1, x2], [y1, y2], linewidth=1.2, alpha=0.06 + 0.32 * intensity, solid_capstyle="round")
        disk_lines.append(ln)

photons_pos = np.zeros((N_PHOTONS, 2))
photons_vel = np.zeros((N_PHOTONS, 2))
photons_alive = np.ones(N_PHOTONS, dtype=bool)

def reset_photon(i):
    y = np.random.uniform(-SPAWN_Y_RANGE, SPAWN_Y_RANGE)
    photons_pos[i] = np.array([SPAWN_X, y])
    vy = np.random.normal(0, 0.05)
    photons_vel[i] = np.array([PHOTON_SPEED, vy])

for i in range(N_PHOTONS):
    reset_photon(i)

photon_trails_x = [[] for _ in range(N_PHOTONS)]
photon_trails_y = [[] for _ in range(N_PHOTONS)]
trail_lines = []
for _ in range(min(N_PHOTONS, 120)):
    ln, = ax.plot([], [], linewidth=0.8, alpha=0.9)
    trail_lines.append(ln)

def gravitational_deflection(pos, vel):
    r = np.hypot(pos[0], pos[1]) + 1e-6
    dir_to_center = -pos / r
    v = vel / (np.linalg.norm(vel) + 1e-9)
    v_perp = np.array([-v[1], v[0]])
    alpha = 4 * G * M / (C**2 * r**2)
    a = alpha * (0.55 * dir_to_center + 0.45 * v_perp)
    return a

def update(frame):
    t = frame / FPS
    rot = 1.1 * t
    idx = 0
    for r in radii:
        for ang in theta:
            ang1 = ang + rot*(1.2 - 0.5*(r - DISK_INNER)/(DISK_OUTER - DISK_INNER))
            ang2 = ang1 + (2*np.pi/DISK_PARTS)
            x1, y1 = r*np.cos(ang1), r*np.sin(ang1)
            x2, y2 = r*np.cos(ang2), r*np.sin(ang2)
            line = disk_lines[idx]
            line.set_data([x1, x2], [y1, y2])
            doppler = 0.5 + 0.5*np.cos(ang1 - rot)
            line.set_color((1.0, 0.7*(0.5+doppler*0.5), 0.2*(0.6+doppler*0.4), 0.07 + 0.22*doppler))
            idx += 1

    dt = 0.035
    for i in range(N_PHOTONS):
        if not photons_alive[i]:
            reset_photon(i)
            photons_alive[i] = True
            photon_trails_x[i] = []
            photon_trails_y[i] = []

        a = gravitational_deflection(photons_pos[i], photons_vel[i])
        photons_vel[i] += a * dt
        speed = np.linalg.norm(photons_vel[i])
        if speed > 1e-9:
            photons_vel[i] = photons_vel[i] / speed * PHOTON_SPEED
        photons_pos[i] += photons_vel[i] * dt

        photon_trails_x[i].append(photons_pos[i][0])
        photon_trails_y[i].append(photons_pos[i][1])
        if len(photon_trails_x[i]) > 60:
            photon_trails_x[i] = photon_trails_x[i][-60:]
            photon_trails_y[i] = photon_trails_y[i][-60:]

        if np.hypot(*photons_pos[i]) < BH_RADIUS or photons_pos[i][0] > DESPAWN_X or abs(photons_pos[i][1]) > 3.4:
            photons_alive[i] = False

    for j, ln in enumerate(trail_lines):
        if j < N_PHOTONS:
            ln.set_data(photon_trails_x[j], photon_trails_y[j])
            ln.set_alpha(0.85)
        else:
            ln.set_data([], [])

    if frame % 2 == 0:
        new_s = stars_s * np.random.uniform(0.96, 1.04, N_STARS)
        star_scatter.set_sizes(new_s)

    return disk_lines + trail_lines

anim = FuncAnimation(fig, update, frames=int(FPS*DURATION_S), interval=1000/FPS, blit=False)
plt.show()
