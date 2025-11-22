# Simulador Marcona

Este repositorio contiene una simulación simple de un tajo minero y herramientas para visualizar su efecto sobre el relieve.

Contenido
- `marcona_sim.cpp` : simulación en C++ (genera salida ASCII).
- `marcona_sim.exe` : ejecutable compilado (si fue creado en este equipo).
- `plot_marcona.py` : script Python que genera `before.png`, `after.png`, frames PNG y `marcona_anim.gif` (colormap + GIF).
- `plot_marcona_plotly.py` : script Python que genera `marcona_interactive.html` (heatmap animado + superficie 3D interactiva).
- `frame_*.png` : frames intermedios generados por `plot_marcona.py`.
- `before.png`, `after.png`, `marcona_anim.gif` : mapas y animación generados.
- `before_thumb.png`, `after_thumb.png` : miniaturas.
- `marcona_anim.mp4`, `marcona_anim.webm` : vídeos generados desde frames.

Requisitos (entorno Python)
- Python 3.10+ (se recomienda usar un virtualenv)
- Paquetes (también listados en `requirements.txt`):
  - numpy
  - matplotlib
  - imageio
  - imageio-ffmpeg
  - pillow
  - plotly

Instrucciones rápidas
1. Preparar entorno Python (desde la raíz del repo):

```powershell
# crear y activar venv
python -m venv .venv
.\.venv\Scripts\Activate.ps1
# instalar dependencias
python -m pip install -r requirements.txt
```

2. Generar mapas y GIF (opcional):

```powershell
# genera before.png, after.png, frame_*.png y marcona_anim.gif
.\.venv\Scripts\python.exe plot_marcona.py
```

3. Generar HTML interactivo:

```powershell
.\.venv\Scripts\python.exe plot_marcona_plotly.py
# abre marcona_interactive.html en el navegador
```

4. Compilar y ejecutar el simulador C++ (si tienes g++ instalado):

```powershell
# compilar
g++ -std=c++17 -O2 -Wall -o marcona_sim.exe marcona_sim.cpp
# ejecutar
.\marcona_sim.exe
```

Cómo subir a GitHub (pasos locales)
1. Crea un repositorio nuevo en GitHub llamado `simulador-marcona` (público).
2. En tu máquina, desde la carpeta `D:\simu` ejecuta:

```powershell
git init
git add .
git commit -m "Simulador Marcona: código y visualizaciones"
# añade el remoto (reemplaza <YOUR-URL> por la URL que GitHub te da)
git remote add origin <YOUR-URL>
git branch -M main
git push -u origin main
```

Licencia
- Incluyo un `LICENSE` con MIT por defecto.

Contacto
- Si quieres que prepare un release, reduzca los assets o haga CI (GitHub Actions) para generar automáticamente los artefactos, dímelo y lo configuro.

# soberondaniel0@gmail.com
