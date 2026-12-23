#include <iostream>
#include <vector>
#include <algorithm> // Necesario para usar swap()

using namespace std;

// Función para ordenar un vector usando Selection Sort
void selectionSort(vector<int>& aArr) {
    int iN = aArr.size();
    
    for (int i = 0; i < iN - 1; i++) {
        // Encontrar el índice del elemento mínimo en la porción no ordenada
        int iMinIndex = i;
        for (int j = i + 1; j < iN; j++) {
            if (aArr[j] < aArr[iMinIndex]) {
                iMinIndex = j;
            }
        }
        
        // Intercambiar el elemento mínimo encontrado con el primer elemento de la sección no ordenada
        if (iMinIndex != i) {
            swap(aArr[i], aArr[iMinIndex]);
        }
    }
}

// --- Código para probarlo ---
int main() {
    // Datos del ejemplo
    vector<int> aNumeros = {8, 3, 6, 2, 5};
    
    cout << "Vector original: ";
    for(int iNum : aNumeros) cout << iNum << " ";
    cout << endl;
    
    // Llamamos a la función
    selectionSort(aNumeros);
    
    cout << "Vector ordenado: ";
    for(int iNum : aNumeros) cout << iNum << " ";
    cout << endl;
    
    return 0;
}