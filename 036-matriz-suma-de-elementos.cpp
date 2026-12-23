#include <iostream>

using namespace std;

int main() {
    int iFilas, iColumnas;
    
    cout << "Ingrese el numero de filas: ";
    cin >> iFilas;
    cout << "Ingrese el numero de columnas: ";
    cin >> iColumnas;
    
    int aMatriz[50][50];
    
    cout << "Ingrese los elementos" << endl;
    for (int i = 0; i < iFilas; i++) {
        for (int j = 0; j < iColumnas; j++) {
            cout << "A [" << i << "][" << j << "]: ";
            cin >> aMatriz[i][j];
        }
    }
    
    for (int i = 0; i < iFilas; i++) {
        for (int j = 0; j <  iColumnas; j++) {
        
            cout << aMatriz[i][j] << "\t";
        }
        cout << endl; 
    }

    return 0;
}
