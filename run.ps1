# Script útil para Windows PowerShell
# Ejecuta compilación (si g++ está disponible) y genera visualizaciones

# Activar venv
if (Test-Path .\.venv\Scripts\Activate.ps1) {
    Write-Output "Activando venv..."
    . .\.venv\Scripts\Activate.ps1
} else {
    Write-Output "No se encontró .venv. Crea uno con: python -m venv .venv"
}

# Compilar C++ si g++ existe
if (Get-Command g++ -ErrorAction SilentlyContinue) {
    g++ -std=c++17 -O2 -Wall -o marcona_sim.exe marcona_sim.cpp
    Write-Output "Compilado marcona_sim.exe"
} else {
    Write-Output "g++ no está en PATH. Instala MinGW/MSYS2 o usa Visual Studio Developer Prompt."
}

# Ejecutar simulador C++ (opcional)
if (Test-Path .\marcona_sim.exe) {
    Write-Output "Ejecutando simulador C++..."
    .\marcona_sim.exe
}

# Generar visualizaciones Python
if (Test-Path .venv) {
    .\.venv\Scripts\python.exe plot_marcona.py
    .\.venv\Scripts\python.exe plot_marcona_plotly.py
} else {
    Write-Output "Crea e instala dependencias en .venv antes de ejecutar las visualizaciones Python."
}
