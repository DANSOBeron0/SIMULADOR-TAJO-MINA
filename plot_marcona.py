import numpy as np
import matplotlib.pyplot as plt
import imageio
import os

# Datos del relieve (copiados desde marcona_sim.cpp)
relieve_original = np.array([
    [85.0, 90.0, 95.0, 98.0, 97.0, 90.0, 80.0],
    [90.0, 95.0, 100.0, 102.0, 101.0, 95.0, 85.0],
    [80.0, 85.0, 90.0, 92.0, 91.0, 85.0, 75.0],
    [75.0, 80^0, 85.0, 87.0, 86.0, 80.0, 70.0],
    [70.0, 75.0, 80.0, 82.0, 81.0, 75.0, 65.0]
])

# Note: there was a typo in one element (80^0) if present; fix it safely
relieve_original = relieve_original.astype(float)
relieve_original[3,1] = 80.0

# Parámetros del tajo (mismos que C++): centro 2,3, profundidad 50m, el centro -5m adicional
centro = (2, 3)
profundidad = 50.0
extra_central = 5.0

# Frames
pasos = 12
out_dir = os.path.dirname(__file__)
frames = []
filenames = []

# precompute vmin/vmax using original and final
final = relieve_original.copy()
ci, cj = centro
for i in range(ci-1, ci+2):
    for j in range(cj-1, cj+2):
        if 0 <= i < final.shape[0] and 0 <= j < final.shape[1]:
            final[i,j] -= profundidad
            if (i,j) == (ci,cj):
                final[i,j] -= extra_central

vmin = final.min()
vmax = relieve_original.max()

# generar frames
for paso in range(pasos+1):
    frac = paso / pasos
    frame = relieve_original.copy()
    for i in range(ci-1, ci+2):
        for j in range(cj-1, cj+2):
            if 0 <= i < frame.shape[0] and 0 <= j < frame.shape[1]:
                extra = extra_central if (i,j) == (ci,cj) else 0.0
                frame[i,j] -= frac * (profundidad + extra)

    # plot
    fig, ax = plt.subplots(figsize=(6,4))
    cax = ax.imshow(frame, cmap='terrain', vmin=vmin, vmax=vmax, origin='upper')
    ax.set_title(f'Paso {paso} / {pasos}')
    ax.set_xticks(range(frame.shape[1]))
    ax.set_yticks(range(frame.shape[0]))
    ax.set_xticklabels([])
    ax.set_yticklabels([])
    # add colorbar
    plt.colorbar(cax, ax=ax, fraction=0.046, pad=0.04, label='Elevacion (m)')

    fname = os.path.join(out_dir, f'frame_{paso:02d}.png')
    fig.savefig(fname, bbox_inches='tight')
    plt.close(fig)
    filenames.append(fname)

# guardamos before/after
plt.imsave(os.path.join(out_dir, 'before.png'), relieve_original, cmap='terrain', vmin=vmin, vmax=vmax)
plt.imsave(os.path.join(out_dir, 'after.png'), final, cmap='terrain', vmin=vmin, vmax=vmax)

# crear GIF
images = [imageio.imread(fn) for fn in filenames]
imageio.mimsave(os.path.join(out_dir, 'marcona_anim.gif'), images, duration=0.4)

# --- Generar mapas con contornos (contourf + contour) para ver el cambio claramente ---
def save_contour(map_data, fname, title, vmin, vmax, cmap='terrain'):
    fig, ax = plt.subplots(figsize=(6,4))
    # filled contour (smooth colormap)
    cf = ax.contourf(map_data, levels=20, cmap=cmap, vmin=vmin, vmax=vmax, origin='upper')
    # contour lines
    cs = ax.contour(map_data, levels=10, colors='k', linewidths=0.8, origin='upper')
    ax.clabel(cs, fmt='%1.0f', fontsize=8)
    ax.set_title(title)
    ax.set_xticks([])
    ax.set_yticks([])
    plt.colorbar(cf, ax=ax, fraction=0.046, pad=0.04, label='Elevacion (m)')
    fig.savefig(fname, bbox_inches='tight', dpi=150)
    plt.close(fig)

# guardar mapas con contornos
save_contour(relieve_original, os.path.join(out_dir, 'before_contours.png'), 'Before (contours + colormap)', vmin, vmax)
save_contour(final, os.path.join(out_dir, 'after_contours.png'), 'After (contours + colormap)', vmin, vmax)

# mapa de diferencia (before - after) para resaltar la excavación
diff = relieve_original - final
dvmin = diff.min()
dvmax = diff.max()
fig, ax = plt.subplots(figsize=(6,4))
cf = ax.contourf(diff, levels=20, cmap='RdYlBu_r', vmin=dvmin, vmax=dvmax, origin='upper')
cs = ax.contour(diff, levels=10, colors='k', linewidths=0.8, origin='upper')
ax.clabel(cs, fmt='%1.1f', fontsize=8)
ax.set_title('Difference (Before - After)')
ax.set_xticks([])
ax.set_yticks([])
plt.colorbar(cf, ax=ax, fraction=0.046, pad=0.04, label='Delta Elevacion (m)')
fig.savefig(os.path.join(out_dir, 'diff_contours.png'), bbox_inches='tight', dpi=150)
plt.close(fig)

print('Generado: before.png, after.png, marcona_anim.gif, before_contours.png, after_contours.png, diff_contours.png en', out_dir)
