#include <iostream>
#include <vector>

using namespace std;

void leerArreglo(int aArreglo[], int iN) {
    cout << "Ingreso de valores: " << endl;
    for (int i = 0; i < iN; i++) {
        cout << "Elemento [" << i+1 << "]: ";
        cin >> aArreglo[i];
    }
}
 
void mostrarArreglo(int aArreglo[], int iN) {
    cout << "Arreglo : " << endl;
    cout << "[ ";
    for (int i = 0; i < iN; i++) {
        cout << aArreglo[i] << " ";
    }
    cout << "]" << endl;
}

int busquedaSecuencial(int aArreglo[], int iN, int iValor, int& oIteracion) {
    int iIndice = -1;
    oIteracion = 0;
    for (int i = 0; i < iN; i++) {
        oIteracion++;
        if (aArreglo[i] == iValor) {
            iIndice = i;
            break;
        }
    }
    return iIndice;
}

void mostrarResultado(int aArreglo[], int iValor, int iIndice, int iIteracion) {
    if (iIndice != -1) {
        cout << "Valor buscado: " << iValor << endl;
        cout << "Indice: " << iIndice << endl;
        cout << "Iteracion: " << iIteracion << endl;
        cout << "Contenido:  arreglo[" << iIndice << "] = " << aArreglo[iIndice] << endl;
    } else {
        cout << "El valor " << iValor << " NO se encontro en el arreglo" << endl;
    }
}

int main() {
    int iN, iValor, iIteracion;
    int aArreglo[100];

    cout << "Ingrese la cantidad de elementos del arreglo: ";
    cin >> iN;

    leerArreglo(aArreglo, iN);
    mostrarArreglo(aArreglo, iN);

    cout << "Que valor desea buscar? ";
    cin >> iValor;

    int iIndice = busquedaSecuencial(aArreglo, iN, iValor, iIteracion);
    mostrarResultado(aArreglo, iValor, iIndice, iIteracion);

    return 0;
}