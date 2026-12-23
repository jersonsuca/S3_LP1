#include <iostream>

using namespace std;

int main()
{
    int iFilas, iColumnas;
    float dSuma;

    cout << "Ingrese la cantidad de filas: ";
    cin >> iFilas;
    cout << "Ingrese la cantidad de columnas: ";
    cin >> iColumnas;
    
    int aMatriz[iFilas][iColumnas];

    for (int i = 0; i < iFilas; i++) {
        for (int j = 0; j < iColumnas; j++) {
            cout << "Ingrese el valor para [" << i << "][" << j << "]: ";
            cin >> aMatriz[i][j];                  
            dSuma+= aMatriz[i][j];
        }
    }
    
    cout << endl;
    
    cout << "ARREGLO BIDIMENSIONAL"<<endl;
                      
    cout << endl;
    
    for (int i = 0; i < iFilas; i++) {
        for (int j = 0; j < iColumnas; j++) {
            cout << aMatriz[i][j] << "\t ";
        }
        cout << endl;
    }
    
    cout << "La suma de todos los elementos es: " << dSuma << endl;
}