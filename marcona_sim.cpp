#include <iostream>
#include <vector>
#include <iomanip>
#include <thread>
#include <chrono>
#include <windows.h>
#include <string>

using namespace std;

// Dimensiones de nuestra 'zona geográfica' simplificada
const int FILAS = 5;
const int COLUMNAS = 7;

void imprimir_relieve(const vector<vector<double>>& relieve, const string& titulo) {
    cout << "### " << titulo << " ###" << endl;
    cout << "  ";
    for (int j = 0; j < COLUMNAS; ++j) {
        cout << "Col " << j << "  ";
    }
    cout << endl;

    for (int i = 0; i < FILAS; ++i) {
        cout << "Fila " << i << " |";
        for (int j = 0; j < COLUMNAS; ++j) {
            cout << fixed << setprecision(1) << relieve[i][j] << " |";
        }
        cout << endl;
    }
    cout << "---------------------------------" << endl;
}

// Mapea una elevación a un carácter ASCII según su normalización entre min y max
char elev_to_char(double elev, double minE, double maxE) {
    const string shades = " .:-=+*#%@"; // 10 niveles
    if (maxE <= minE) return shades.back();
    double norm = (elev - minE) / (maxE - minE);
    int idx = static_cast<int>(norm * (shades.size() - 1) + 0.5);
    if (idx < 0) idx = 0;
    if (idx >= (int)shades.size()) idx = (int)shades.size() - 1;
    return shades[idx];
}

void imprimir_ascii(const vector<vector<double>>& relieve, const string& titulo) {
    // Buscar min y max para normalizar
    double minE = numeric_limits<double>::infinity();
    double maxE = -numeric_limits<double>::infinity();
    for (int i = 0; i < FILAS; ++i)
        for (int j = 0; j < COLUMNAS; ++j) {
            minE = min(minE, relieve[i][j]);
            maxE = max(maxE, relieve[i][j]);
        }

    // Imprimir sólo el mapa ASCII (más limpio): título y la cuadrícula de caracteres
    cout << titulo << " (min=" << fixed << setprecision(1) << minE << ", max=" << maxE << ")" << endl;
    for (int i = 0; i < FILAS; ++i) {
        for (int j = 0; j < COLUMNAS; ++j) {
            cout << elev_to_char(relieve[i][j], minE, maxE);
        }
        cout << endl;
    }
    cout << string(COLUMNAS, '-') << "\n";
}

// Animación de la excavación en varios pasos
void animar_excavacion(vector<vector<double>> relieve, int centro_fila, int centro_col,
                      double profundidad_excavacion, int pasos, int ms_espera) {
    // Guardamos el relieve original para referencia
    vector<vector<double>> original = relieve;

    for (int paso = 0; paso <= pasos; ++paso) {
    // Imprimimos un encabezado de frame (no limpieza) para que la salida quede en el log
    cout << "=== FRAME " << paso << " / " << pasos << " ===\n";
    double frac = static_cast<double>(paso) / pasos; // 0..1

        // Aplicar excavación proporcional al paso
        vector<vector<double>> frame = original;
        for (int i = centro_fila - 1; i <= centro_fila + 1; ++i) {
            for (int j = centro_col - 1; j <= centro_col + 1; ++j) {
                if (i >= 0 && i < FILAS && j >= 0 && j < COLUMNAS) {
                    double extra = (i == centro_fila && j == centro_col) ? 5.0 : 0.0;
                    frame[i][j] -= frac * (profundidad_excavacion + extra);
                }
            }
        }

    // Títulos y datos
    imprimir_ascii(frame, "Estado (ASCII)");
    cout << flush;
    // Espera
    Sleep(ms_espera);
    }
}

int main() {
    // Inicialización del relieve original (elevaciones en metros)
    vector<vector<double>> relieve_original = {
        {85.0, 90.0, 95.0, 98.0, 97.0, 90.0, 80.0},
        {90.0, 95.0, 100.0, 102.0, 101.0, 95.0, 85.0},
        {80.0, 85.0, 90.0, 92.0, 91.0, 85.0, 75.0},
        {75.0, 80.0, 85.0, 87.0, 86.0, 80.0, 70.0},
        {70.0, 75.0, 80.0, 82.0, 81.0, 75.0, 65.0}
    };

    // Parámetros del tajo
    int centro_fila = 2;
    int centro_col = 3;
    double profundidad_excavacion = 50.0; // metros
    int pasos = 12; // cuantos frames de animación
    int ms_espera = 400; // ms entre frames

    // Mostrar estado inicial (ASCII) y luego animar
    imprimir_ascii(relieve_original, "Relieve Inicial (ASCII)");
    Sleep(600);

    animar_excavacion(relieve_original, centro_fila, centro_col, profundidad_excavacion, pasos, ms_espera);

    // Estado final (para que quede impreso al final)
    vector<vector<double>> final_relieve = relieve_original;
    for (int i = centro_fila - 1; i <= centro_fila + 1; ++i)
        for (int j = centro_col - 1; j <= centro_col + 1; ++j)
            if (i >= 0 && i < FILAS && j >= 0 && j < COLUMNAS) {
                final_relieve[i][j] -= profundidad_excavacion;
                if (i == centro_fila && j == centro_col) final_relieve[i][j] -= 5.0;
            }

    imprimir_ascii(final_relieve, "Relieve Modificado (ASCII)");

    return 0;
}