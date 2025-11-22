import numpy as np
import plotly.graph_objects as go
import plotly.io as pio
from plotly.subplots import make_subplots
import os
import imageio

# Datos
relieve_original = np.array([
    [85.0, 90.0, 95.0, 98.0, 97.0, 90.0, 80.0],
    [90.0, 95.0, 100.0, 102.0, 101.0, 95.0, 85.0],
    [80.0, 85.0, 90.0, 92.0, 91.0, 85.0, 75.0],
    [75.0, 80.0, 85.0, 87.0, 86.0, 80.0, 70.0],
    [70.0, 75.0, 80.0, 82.0, 81.0, 75.0, 65.0]
])

ci, cj = 2, 3
profundidad = 50.0
extra = 5.0

# calcular final
final = relieve_original.copy()
for i in range(ci-1, ci+2):
    for j in range(cj-1, cj+2):
        if 0 <= i < final.shape[0] and 0 <= j < final.shape[1]:
            final[i,j] -= profundidad
            if (i,j) == (ci,cj):
                final[i,j] -= extra

# crear frames para animación
pasos = 12
frames = []
for paso in range(pasos+1):
    frac = paso / pasos
    frame = relieve_original.copy()
    for i in range(ci-1, ci+2):
        for j in range(cj-1, cj+2):
            if 0 <= i < frame.shape[0] and 0 <= j < frame.shape[1]:
                extra_v = extra if (i,j) == (ci,cj) else 0.0
                frame[i,j] -= frac * (profundidad + extra_v)
    frames.append(frame)

# interactive HTML with heatmap + 3D surface + slider (subplots)
x = np.arange(relieve_original.shape[1])
y = np.arange(relieve_original.shape[0])

# define color range and palettes (ajustables)
zmin = final.min()
zmax = relieve_original.max()
# Paletas: cambia aquí si quieres otra (ej: 'viridis','plasma','cividis','YlOrRd')
heatmap_cmap = 'cividis'
surface_cmap = 'viridis'

fig = make_subplots(rows=1, cols=2, specs=[[{"type":"heatmap"}, {"type":"surface"}]], horizontal_spacing=0.08,
                    subplot_titles=("Heatmap (evolucion)", "Surface (final)"))

# initial heatmap trace (colormap with hover info)
hm = go.Heatmap(z=frames[0], x=x, y=y, colorscale=heatmap_cmap, zmin=zmin, zmax=zmax, showscale=True,
                hovertemplate='x=%{x}<br>y=%{y}<br>elev=%{z:.1f} m<extra></extra>')
fig.add_trace(hm, row=1, col=1)


# initial 3D surface (we'll animate it too)
surf = go.Surface(z=frames[0], x=x, y=y, colorscale=surface_cmap, showscale=True,
                  colorbar=dict(title='Elev (m)'), hovertemplate='x=%{x}<br>y=%{y}<br>elev=%{z:.1f} m<extra></extra>')
fig.add_trace(surf, row=1, col=2)

# --- marcar el tajo (3x3) con un contorno y el centro con un marker ---
pit_i0, pit_j0 = ci-1, cj-1
pit_i1, pit_j1 = ci+1, cj+1
# contorno (coords in heatmap axes: x - columns, y - rows)
contour_x = [pit_j0, pit_j1+1, pit_j1+1, pit_j0, pit_j0]
contour_y = [pit_i0, pit_i0, pit_i1+1, pit_i1+1, pit_i0]
fig.add_trace(go.Scatter(x=contour_x, y=contour_y, mode='lines', line=dict(color='black', width=2),
                         showlegend=False, hoverinfo='skip'), row=1, col=1)
# center marker
fig.add_trace(go.Scatter(x=[cj], y=[ci], mode='markers+text', marker=dict(color='red', size=8),
                         text=['Center'], textposition='top center', showlegend=False,
                         hovertemplate='center (%{x}, %{y})<extra></extra>'), row=1, col=1)

# frames for slider animation: update both heatmap (trace 0) and surface (trace 1)
plotly_frames = []
for idx, fr in enumerate(frames):
    frame_hm = go.Heatmap(z=fr, x=x, y=y, colorscale=heatmap_cmap, zmin=zmin, zmax=zmax,
                          hovertemplate='x=%{x}<br>y=%{y}<br>elev=%{z:.1f} m<extra></extra>')
    frame_surf = go.Surface(z=fr, x=x, y=y, colorscale=surface_cmap, showscale=False,
                            hovertemplate='x=%{x}<br>y=%{y}<br>elev=%{z:.1f} m<extra></extra>')
    # The Frame.data must match subplot trace order: left heatmap, right surface
    plotly_frames.append(go.Frame(data=[frame_hm, frame_surf], name=str(idx)))

fig.frames = plotly_frames

# layout with slider and play/pause
steps = []
for i in range(len(plotly_frames)):
    steps.append({
        'args': [[str(i)], {'frame': {'duration': 400, 'redraw': True}, 'mode': 'immediate'}],
        'label': str(i),
        'method': 'animate'
    })

sliders = [{'active':0, 'pad':{'t':50}, 'steps':steps}]

fig.update_layout(
    title='Evolucion de la Excavacion',
    sliders=sliders,
    height=600,
    updatemenus=[{
        'type':'buttons', 'x':0.1, 'y':1.05, 'showactive':False,
        'buttons':[{
            'label':'Play', 'method':'animate', 'args':[None, {'frame':{'duration':400, 'redraw':True}, 'fromcurrent':True}]
        },{
            'label':'Pause', 'method':'animate', 'args':[[None], {'frame':{'duration':0, 'redraw':False}, 'mode':'immediate'}]
        }]
    }]
)

# set axis labels (coordinates) for heatmap
fig.update_xaxes(title_text='Columna (x)', row=1, col=1)
fig.update_yaxes(title_text='Fila (y)', row=1, col=1, autorange='reversed')

# write HTML
out = os.path.join(os.path.dirname(__file__), 'marcona_interactive.html')
pio.write_html(fig, file=out, auto_open=False)
print('Generado:', out)

# --- generar miniaturas (thumbnails) a partir de before.png/after.png si existen ---
try:
    from PIL import Image
    root = os.path.dirname(__file__)
    before = os.path.join(root, 'before.png')
    after = os.path.join(root, 'after.png')
    if os.path.exists(before):
        im = Image.open(before)
        im.thumbnail((320, 240))
        im.save(os.path.join(root, 'before_thumb.png'))
    if os.path.exists(after):
        im = Image.open(after)
        im.thumbnail((320, 240))
        im.save(os.path.join(root, 'after_thumb.png'))
    print('Miniaturas creadas: before_thumb.png, after_thumb.png')
except Exception as e:
    print('No se pudieron crear miniaturas:', e)

# --- Exportar MP4 y WEBM desde los frames PNG si existen ---
try:
    video_mp4 = os.path.join(os.path.dirname(__file__), 'marcona_anim.mp4')
    video_webm = os.path.join(os.path.dirname(__file__), 'marcona_anim.webm')
    imgs = []
    for i in range(len(frames)):
        fn = os.path.join(os.path.dirname(__file__), f'frame_{i:02d}.png')
        if os.path.exists(fn):
            imgs.append(imageio.imread(fn))
    if imgs:
        # mp4
        imageio.mimsave(video_mp4, imgs, fps=4)
        # webm
        imageio.mimsave(video_webm, imgs, fps=4, format='WEBM')
        print('Videos creados:', video_mp4, video_webm)
    else:
        print('No hay frames PNG para crear video.')
except Exception as e:
    print('Error creando videos:', e)
