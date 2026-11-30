import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap
import numpy as np


def ellipsoid_mesh(cx, cy, cz, rx, ry, rz, nu=40, nv=50):
    u = np.linspace(0, np.pi, nu)
    v = np.linspace(0, 2 * np.pi, nv)
    u, v = np.meshgrid(u, v)
    x = cx + rx * np.sin(u) * np.cos(v)
    y = cy + ry * np.sin(u) * np.sin(v)
    z = cz + rz * np.cos(u)
    return x, y, z


fig = plt.figure(figsize=(11, 8))
ax = fig.add_subplot(111, projection="3d")

# ==========================================
# 1. RÓŻA Z ŁODYGĄ I LIŚĆMI (po lewej)
# ==========================================
rose_offset_x = -1.15
rose_offset_z = 0.75

u = np.linspace(0, 1, 130)
v = np.linspace(0, 2 * np.pi, 240)
u, v = np.meshgrid(u, v)

petals = 6
a = 0.85
b = 0.22

wave = np.sin(petals * v)
r = a * (
    1
    - 0.45 * ((5 / 4) * ((1 - (petals * v / np.pi) % 2) ** 2) - 1 / 4) ** 2
    + 0.08 * np.sin(2 * petals * v) * u
)
rx_rose = rose_offset_x + u * r * np.cos(v)
ry_rose = u * r * np.sin(v)
rz_rose = (
    rose_offset_z
    + b * (1 - u) ** 1.7 * wave
    + 0.36 * (u**1.8)
    + 0.03 * np.cos(petals * v) * (1 - u)
)

rose_cmap = LinearSegmentedColormap.from_list(
    "deep_rose",
    ["#590514", "#a80c28", "#e11d48", "#fb7185"],
)
shade = np.clip(
    0.35 + 0.65 * (0.6 * u + 0.4 * (rz_rose - rz_rose.min()) / (rz_rose.max() - rz_rose.min() + 1e-9)),
    0,
    1,
)
ax.plot_surface(
    rx_rose,
    ry_rose,
    rz_rose,
    facecolors=rose_cmap(shade),
    edgecolor="none",
    alpha=0.98,
    antialiased=True,
)

# Zielona łodyga pod różą
z_base = float(rz_rose.min()) + 0.04
stem_z = np.linspace(z_base - 1.55, z_base + 0.02, 50)
theta = np.linspace(0, 2 * np.pi, 36)
stem_z_grid, theta_grid = np.meshgrid(stem_z, theta)

bend_x = 0.05 * np.sin((stem_z_grid - z_base) * 2.2)
bend_y = 0.03 * (stem_z_grid - z_base)
stem_r = 0.038

ax.plot_surface(
    rose_offset_x + stem_r * np.cos(theta_grid) + bend_x,
    stem_r * np.sin(theta_grid) + bend_y,
    stem_z_grid,
    color="#2d6a4f",
    edgecolor="none",
    alpha=0.98,
    antialiased=True,
)

# Dwa zielone listki na łodydze
leaf_cmap = LinearSegmentedColormap.from_list("leaf_green", ["#1b4332", "#40916c"])
lu = np.linspace(0, 1, 30)
lv = np.linspace(-1, 1, 30)
lu, lv = np.meshgrid(lu, lv)

leaf_width = 0.20 * np.sin(np.pi * lu) * (1 - 0.25 * lu)
leaf_local_x = 0.48 * lu
leaf_local_y = leaf_width * lv
leaf_local_z = 0.06 * np.sin(np.pi * lu) - 0.05 * (lv**2)
leaf_colors = leaf_cmap(np.clip(0.2 + 0.8 * lu, 0, 1))

for angle_deg, tilt_deg, dz_attach, shift_x in [
    (150, -22, -0.50, 0.02),
    (-25, -28, -0.88, 0.03),
]:
    ang = np.radians(angle_deg)
    tilt = np.radians(tilt_deg)
    z_att = z_base + dz_attach
    lx = rose_offset_x + leaf_local_x * np.cos(ang) * np.cos(tilt) - leaf_local_y * np.sin(ang) + shift_x
    ly = leaf_local_x * np.sin(ang) * np.cos(tilt) + leaf_local_y * np.cos(ang)
    lz = z_att + leaf_local_x * np.sin(tilt) + leaf_local_z
    ax.plot_surface(lx, ly, lz, facecolors=leaf_colors, edgecolor="none", alpha=0.96, antialiased=True)

# ==========================================
# 2. KAPIBARA (po prawej, zwrócona w stronę róży)
# ==========================================
fur_main = "#8c583a"
fur_light = "#a66b48"
dark_parts = "#2b1d16"
nose_color = "#3a261d"

# Tułów
bx, by, bz = ellipsoid_mesh(1.05, 0.0, -0.45, 0.72, 0.46, 0.42)
ax.plot_surface(bx, by, bz, color=fur_main, edgecolor="none", antialiased=True)

# Głowa i wydłużony pysk (zwrócony na -x, czyli w stronę róży)
hx, hy, hz = ellipsoid_mesh(0.32, 0.0, -0.22, 0.36, 0.29, 0.27)
ax.plot_surface(hx, hy, hz, color=fur_light, edgecolor="none", antialiased=True)

sx, sy, sz = ellipsoid_mesh(0.03, 0.0, -0.28, 0.22, 0.20, 0.17)
ax.plot_surface(sx, sy, sz, color=fur_light, edgecolor="none", antialiased=True)

# Nos
nx, ny, nz = ellipsoid_mesh(-0.18, 0.0, -0.26, 0.05, 0.09, 0.07, nu=20, nv=24)
ax.plot_surface(nx, ny, nz, color=nose_color, edgecolor="none", antialiased=True)

# Małe uszka i oczy po obu stronach
for side_y in (-1.0, 1.0):
    ex, ey, ez = ellipsoid_mesh(0.45, side_y * 0.18, 0.03, 0.06, 0.04, 0.08, nu=20, nv=24)
    ax.plot_surface(ex, ey, ez, color=dark_parts, edgecolor="none", antialiased=True)

    ox, oy, oz = ellipsoid_mesh(0.18, side_y * 0.21, -0.14, 0.04, 0.03, 0.035, nu=18, nv=20)
    ax.plot_surface(ox, oy, oz, color=dark_parts, edgecolor="none", antialiased=True)

# Cztery krótkie łapki
for leg_x, leg_y in [(0.55, -0.28), (0.55, 0.28), (1.48, -0.28), (1.48, 0.28)]:
    lx, ly, lz = ellipsoid_mesh(leg_x, leg_y, -0.82, 0.13, 0.11, 0.16, nu=22, nv=24)
    ax.plot_surface(lx, ly, lz, color=dark_parts, edgecolor="none", antialiased=True)

# Ustawienia kamery i tła
ax.set_xlim(-2.2, 2.0)
ax.set_ylim(-1.3, 1.3)
ax.set_zlim(-1.1, 1.4)
ax.view_init(elev=20, azim=-68)
ax.set_box_aspect([1.5, 1.0, 0.95])
ax.axis("off")
fig.patch.set_facecolor("#111111")
ax.set_facecolor("#111111")

plt.tight_layout()
plt.show()