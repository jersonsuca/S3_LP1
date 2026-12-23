#include <iostream>
using namespace std;

const int kN = 5;

// Muestra el arreglo con el formato [a, b, c, d, e]
void mostrarArreglo(int aNumeros[], int iN) {
    cout << "[";
    for (int k = 0; k < iN; k++) {
        cout << aNumeros[k];
        if (k < iN - 1) cout << ", ";
    }
    cout << "]";
}

// Intercambia dos elementos del arreglo
void intercambiar(int aNumeros[], int iA, int iB) {
    int iAux = aNumeros[iA];
    aNumeros[iA] = aNumeros[iB];
    aNumeros[iB] = iAux;
}

// Ordena el arreglo con el método burbuja (muestra cada paso como en la prueba de escritorio)
void ordenarBurbuja(int aNumeros[], int iN) {
    for (int i = 0; i < iN - 1; i++) {
        cout << "\nPasada " << i + 1 << " (cuando i=" << i << ") j varia 0 a " << iN - 2 - i << endl;

        for (int j = 0; j < iN - 1 - i; j++) {
            cout << "  j=" << j << ": " << aNumeros[j] << ">" << aNumeros[j + 1] << "? ";

            if (aNumeros[j] > aNumeros[j + 1]) {
                intercambiar(aNumeros, j, j + 1);
                cout << "Si, intercambio <-> ";
                mostrarArreglo(aNumeros, iN);
                cout << endl;
            } else {
                cout << "No" << endl;
            }
        }

        cout << "  Resultado: ";
        mostrarArreglo(aNumeros, iN);
        cout << endl;
    }
}

int main() {
    int aNumeros[kN] = {64, 25, 12, 22, 11};

    cout << "Numeros originales: ";
    mostrarArreglo(aNumeros, kN);
    cout << endl;

    ordenarBurbuja(aNumeros, kN);

    cout << "\nResultado final: ";
    mostrarArreglo(aNumeros, kN);
    cout << endl;

    return 0;
}