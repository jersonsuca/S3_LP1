#include <iostream>

using namespace std;

int main() {
    int aNumeros[5] = {64, 25, 12, 22, 11};

    cout << "Números almacenados en un array = [";
    for (int i = 0; i < 5; i++) {
        cout << aNumeros[i];
        if (i < 4) {
            cout << ", ";
        }
    }
    cout << "]" << endl;

    cout << "\nPrueba de escritorio\n" << endl;
    cout << "Indices : numeros [0] = " << aNumeros[0] << ", numeros [1] = " << aNumeros[1] << ", numeros [2] = " << aNumeros[2] << ", numeros [3] = " << aNumeros[3] << ". numeros [4] = " << aNumeros[4] << endl << endl;

    for (int i = 0; i < 4; i++) {
        cout << "Pasada " << i + 1 << " (i = " << i << "), j varia de 0 a " << 3 - i << ":" << endl << endl;
        
        for (int j = 0; j < 4 - i; j++) {
            cout << "j = " << j << ": " << aNumeros[j] << " > " << aNumeros[j + 1] << "? ";
            if (aNumeros[j] > aNumeros[j + 1]) {
                cout << "Si. Intercambio -> [";
                int iAux = aNumeros[j];
                aNumeros[j] = aNumeros[j + 1];
                aNumeros[j + 1] = iAux;
                
                for (int k = 0; k < 5; k++) {
                    cout << aNumeros[k];
                    if (k < 4) {
                        cout << ", ";
                    }
                }
                cout << "]" << endl << endl;
            } else {
                cout << "No." << endl << endl;
            }
        }
        
        cout << "Resultado: [";
        for (int k = 0; k < 5; k++) {
            cout << aNumeros[k];
            if (k < 4) {
                cout << ", ";
            }
        }
        cout << "]" << endl << endl;
    }

    cout << "Resultado final: [";
    for (int i = 0; i < 5; i++) {
        cout << aNumeros[i];
        if (i < 4) {
            cout << ", ";
        }
    }
    cout << "]" << endl;

    return 0;
}