#include <iostream>
#include <vector>
#include <iomanip>
#include <string>

using namespace std;

// Función auxiliar para imprimir el arreglo de forma bonita
string vectorToString(const vector<int>& aV) {
    string sS = "[ ";
    for (size_t i = 0; i < aV.size(); ++i) {
        sS += to_string(aV[i]);
        if (i < aV.size() - 1) sS += ", ";
    }
    sS += " ]";
    return sS;
}

// Función que ejecuta el método de la burbuja con bandera y muestra la tabla
void ejecutarBurbuja(vector<int> aNotas, string sNombreEscenario) {
    int iN = aNotas.size();
    bool bHuboCambio;
    int iComparacionesTotales = 0;
    int iIntercambiosTotales = 0;
    int iPasadas = 0;

    cout << "\n================================================================" << endl;
    cout << "  ESCENARIO: " << sNombreEscenario << endl;
    cout << "  Arreglo Inicial: " << vectorToString(aNotas) << endl;
    cout << "================================================================" << endl;

    for (int i = 0; i < iN - 1; i++) {
        bHuboCambio = false;
        iPasadas++;
        
        // Imprimir cabecera de la pasada
        cout << "\n--- PASADA " << iPasadas << " (i = " << i << ") ---" << endl;
        cout << "| J | Comparacion | ¿Cambio? | Arreglo Resultante                 | Interc. Acum. |" << endl;
        cout << "|---|-------------|----------|------------------------------------|---------------|" << endl;

        for (int j = 0; j < iN - 1 - i; j++) {
            iComparacionesTotales++;
            bool bCambioEnEstaComparacion = false;
            string sTextoComparacion = to_string(aNotas[j]) + " vs " + to_string(aNotas[j+1]);
            
            // Condición: Ordenar de MAYOR a MENOR
            if (aNotas[j] < aNotas[j + 1]) {
                // Intercambio
                int iTemp = aNotas[j];
                aNotas[j] = aNotas[j + 1];
                aNotas[j + 1] = iTemp;
                bHuboCambio = true;
                bCambioEnEstaComparacion = true;
                iIntercambiosTotales++;
            }

            // Imprimir fila de la tabla
            cout << "| " << j << " | " << setw(11) << left << sTextoComparacion 
                 << " | " << (bCambioEnEstaComparacion ? "   SI   " : "   NO   ") 
                 << " | " << setw(34) << left << vectorToString(aNotas) 
                 << " | " << setw(13) << left << iIntercambiosTotales << " |" << endl;
        }

        cout << "-------------------------------------------------------------------------------------------------" << endl;
        cout << "  Fin de Pasada " << iPasadas << ". Arreglo: " << vectorToString(aNotas) << endl;

        // Verificación de la bandera
        if (!bHuboCambio) {
            cout << "  [!] BANDERA: No hubo cambios en esta pasada. El arreglo ya esta ordenado." << endl;
            cout << "  [!] El algoritmo se DETIENE aqui para ahorrar trabajo." << endl;
            break;
        } else {
            cout << "  [>] BANDERA: Hubo cambios. Continuamos a la siguiente pasada." << endl;
        }
    }

    // --- CÁLCULOS FINALES ---
    double dSuma = 0;
    int iAprobados = 0;
    for (int iNota : aNotas) {
        dSuma += iNota;
        if (iNota >= 11) iAprobados++;
    }
    double dPromedio = dSuma / iN;

    // --- MOSTRAR RESULTADOS ---
    cout << "\n================= RESULTADOS DEL RANKING =================" << endl;
    cout << " Ranking Final (Mayor a Menor): " << vectorToString(aNotas) << endl;
    cout << " Promedio del salon: " << fixed << setprecision(2) << dPromedio << endl;
    cout << " Cantidad de aprobados (>= 11): " << iAprobados << endl;
    cout << "\n================= METRICAS DE TRABAJO ====================" << endl;
    cout << " Comparaciones totales: " << iComparacionesTotales << endl;
    cout << " Intercambios totales : " << iIntercambiosTotales << endl;
    cout << " Pasadas realizadas   : " << iPasadas << endl;
    cout << "==========================================================\n" << endl;
}

int main() {
    // ESCENARIO 1: Caso Base (Desordenado)
    vector<int> aNotasBase = {12, 17, 9, 15, 20, 11, 14, 8};
    ejecutarBurbuja(aNotasBase, "CASO BASE (Desordenado)");

    // ESCENARIO 2: Mejor Caso (Ya ordenado de mayor a menor)
    vector<int> aNotasMejorCaso = {20, 17, 15, 14, 12, 11, 9, 8};
    ejecutarBurbuja(aNotasMejorCaso, "MEJOR CASO (Ya ordenado)");

    // ESCENARIO 3: Peor Caso (Ordenado al revés: de menor a mayor)
    vector<int> aNotasPeorCaso = {8, 9, 11, 12, 14, 15, 17, 20};
    ejecutarBurbuja(aNotasPeorCaso, "PEOR CASO (Al revés)");

    return 0;
}