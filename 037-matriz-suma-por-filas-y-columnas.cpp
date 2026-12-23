// [CORREGIDO] archivo mezclado con varias versiones; se rescato el programa completo (suma por filas y columnas)
#include <iostream>

using namespace std;

int main() {
    int iFilas, iColumnas;

    cout << "Ingrese el numero de filas: ";
    cin >> iFilas;
    cout << "Ingrese el numero de columnas: ";
    cin >> iColumnas;

    int aMatriz[50][50];
    int aSumaCol[50] = {0};

    cout << "Ingreso de elementos";
    for (int i = 0; i < iFilas; i++) {
        for (int j = 0; j < iColumnas; j++) {
            cout << "Elemento [" << i << "][" << j << "]: ";
            cin >> aMatriz[i][j];
            aSumaCol[j] += aMatriz[i][j];
        }
    }

    cout << "Matriz y suma por filas" << endl ;
    for (int i = 0; i < iFilas; i++) {
        int iSumaFila = 0;
        for (int j = 0; j < iColumnas; j++) {
            cout << aMatriz[i][j] << "\t";
            iSumaFila += aMatriz[i][j];
        }
        cout << "| Suma fila: " << iSumaFila << endl;
    }

    cout << "Suma de cada columna:\n";	
    for (int j = 0; j < iColumnas; j++) {
        cout << aSumaCol[j] << "\t";
    }
    cout << endl;

    return 0;
}
