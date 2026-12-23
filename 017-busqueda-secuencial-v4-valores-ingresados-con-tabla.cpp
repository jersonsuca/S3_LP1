#include <iostream>

using namespace std;
int main() {
    int iN, iBuscar;
    int aArreglo[100]; 
    cout << "Ingrese la cantidad de numeros a ingresar: ";
    cin >> iN;
    cout << "Ingrese los " << iN << " numeros:" << endl;
    for (int i = 0; i < iN; i++) {
        cout << "Numero [" << i<< "]: ";
        cin >> aArreglo[i];
    }
    cout << "\nIngrese el numero que va a buscar: ";
    cin >> iBuscar;
    cout << "Arreglo ingresado: [";
    for (int i = 0; i < iN; i++) {
        cout << aArreglo[i];
        if (i < iN - 1)
            cout << ", ";
    }
    cout << "]" << endl;
    cout << "Buscar: " << iBuscar << endl << endl;
    cout << "iteracion\t i\t arreglo[i]\t " << endl;
    int iEncontrado = 0;
    for (int i = 0; i < iN; i++) {
        int iIteracion = i + 1;
        if (aArreglo[i] == iBuscar) {
            cout << iIteracion << "\t\t " << i << "\t " << aArreglo[i] << "\t\t Si" << endl;
            cout << endl << "Elemento encontrado:" << endl;
            cout << "indice: " << i << endl;
            cout << "iteracion: " << iIteracion << endl;
            cout << "contenido: " << aArreglo[i] << endl;
            iEncontrado = 1;
            break;
        } else 
            cout << iIteracion << "\t\t " << i << "\t " << aArreglo[i] << "\t\t No" << endl;
    }
    if (iEncontrado == 0)
        cout << endl << "El numero " << iBuscar << " no se encuentra en el arreglo." << endl;
    return 0;
}