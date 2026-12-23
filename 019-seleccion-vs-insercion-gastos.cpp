#include <iostream>
#include <vector>
#include <iomanip>
#include <string>

using namespace std;

// Variables globales para contar el trabajo de cada algoritmo
int iCompSeleccion = 0, iIntcSeleccion = 0;
int iCompInsercion = 0, iIntcInsercion = 0;

// Función auxiliar para imprimir vectores
void imprimirVector(const vector<int>& aV) {
    cout << "[ ";
    for (int iX : aV) cout << iX << " ";
    cout << "]";
}

// 1 y 4. ORDENAMIENTO POR SELECCIÓN (Mayor a Menor) + Métricas
vector<int> ordenamientoSeleccion(vector<int> aGastos) {
    int iN = aGastos.size();
    iCompSeleccion = 0; 
    iIntcSeleccion = 0;

    cout << "\n--- ORDENAMIENTO POR SELECCION ---" << endl;
    for (int i = 0; i < iN - 1; i++) {
        int iMaxIdx = i; // Suponemos que el actual es el máximo
        for (int j = i + 1; j < iN; j++) {
            iCompSeleccion++;
            if (aGastos[j] > aGastos[iMaxIdx]) { // Buscamos el mayor
                iMaxIdx = j;
            }
        }
        if (iMaxIdx != i) {
            swap(aGastos[i], aGastos[iMaxIdx]);
            iIntcSeleccion++;
            cout << "  Pasada " << i+1 << ": Intercambio -> ";
            imprimirVector(aGastos);
            cout << endl;
        } else {
            cout << "  Pasada " << i+1 << ": Sin intercambio -> ";
            imprimirVector(aGastos);
            cout << endl;
        }
    }
    return aGastos;
}

// 4. ORDENAMIENTO POR INSERCIÓN (Mayor a Menor) + Métricas (Para comparar)
void ordenamientoInsercion(vector<int> aGastos) {
    int iN = aGastos.size();
    iCompInsercion = 0; 
    iIntcInsercion = 0;
    
    for (int i = 1; i < iN; i++) {
        int iKey = aGastos[i];
        int j = i - 1;
        iCompInsercion++; // Comparación inicial del while
        while (j >= 0 && aGastos[j] < iKey) {
            aGastos[j + 1] = aGastos[j];
            j--;
            iIntcInsercion++;
            if (j >= 0) iCompInsercion++; // Siguiente comparación
        }
        aGastos[j + 1] = iKey;
    }
}

// Función principal para procesar un escenario
void procesarEscenario(vector<int> aGastosOriginales, string sNombreEscenario) {
    cout << "\n=======================================================" << endl;
    cout << "  ESCENARIO: " << sNombreEscenario << endl;
    cout << "  Gastos Originales: "; imprimirVector(aGastosOriginales); cout << endl;
    cout << "=======================================================" << endl;

    vector<string> aDias = {"Lunes", "Martes", "Miercoles", "Jueves", "Viernes", "Sabado", "Domingo"};
    
    // 3. Búsqueda Secuencial del gasto más alto en la lista ORIGINAL
    int iMaxGasto = aGastosOriginales[0];
    int iPosMax = 0;
    for (int i = 1; i < aGastosOriginales.size(); i++) {
        if (aGastosOriginales[i] > iMaxGasto) {
            iMaxGasto = aGastosOriginales[i];
            iPosMax = i;
        }
    }
    cout << "-> Busqueda Secuencial: El gasto mas alto fue " << iMaxGasto << " el dia " << aDias[iPosMax] << endl;

    // 1. Ordenamiento por Selección
    vector<int> aGastosOrdenados = ordenamientoSeleccion(aGastosOriginales);
    
    cout << "\nRanking de Gastos (Mayor a Menor): "; imprimirVector(aGastosOrdenados); cout << endl;

    // 2. Total, Promedio y días por encima del promedio
    double dTotal = 0;
    for (int iG : aGastosOriginales) dTotal += iG;
    double dPromedio = dTotal / aGastosOriginales.size();
    
    int iDiasPorEncima = 0;
    for (int iG : aGastosOriginales) {
        if (iG > dPromedio) iDiasPorEncima++;
    }

    cout << "\n--- CALCULOS ---" << endl;
    cout << "  Total gastado: S/ " << dTotal << endl;
    cout << "  Promedio diario: S/ " << fixed << setprecision(2) << dPromedio << endl;
    cout << "  Dias por encima del promedio: " << iDiasPorEncima << endl;

    // 4. Comparación de métricas
    ordenamientoInsercion(aGastosOriginales); // Solo ejecutamos para obtener sus contadores

    cout << "\n--- COMPARACION DE METRICAS ---" << endl;
    cout << "  SELECCION -> Comparaciones: " << iCompSeleccion << " | Intercambios: " << iIntcSeleccion << endl;
    cout << "  INSERCION -> Comparaciones: " << iCompInsercion << " | Intercambios: " << iIntcInsercion << endl;
    if (iCompSeleccion < iCompInsercion) cout << "  * Seleccion hizo menos comparaciones en este escenario." << endl;
    else cout << "  * Insercion hizo menos comparaciones en este escenario." << endl;
}

int main() {
    // Escenario Original
    vector<int> aGastos = {12, 5, 20, 8, 15, 3, 10};
    procesarEscenario(aGastos, "CASO BASE (Desordenado)");

    // Escenario Extra 1: Ya ordenado (Mayor a menor)
    vector<int> aGastosOrdenados = {20, 15, 12, 10, 8, 5, 3};
    procesarEscenario(aGastosOrdenados, "ESCENARIO EXTRA 1 (Ya ordenado)");

    // Escenario Extra 2: Invertido (Menor a mayor)
    vector<int> aGastosInvertidos = {3, 5, 8, 10, 12, 15, 20};
    procesarEscenario(aGastosInvertidos, "ESCENARIO EXTRA 2 (Invertido)");

    return 0;
}