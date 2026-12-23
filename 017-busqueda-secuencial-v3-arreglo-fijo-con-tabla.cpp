#include <iostream>

using namespace std;

int main() {
    int aArreglo[5] = {64, 25, 12, 22, 11};
    int iBuscar;
    cout << "BUSQUEDA SECUENCIAL" << endl;
    cout << "Ingrese el numero que desea buscar: ";
    cin >> iBuscar;
    cout << "Arreglo: [64, 25, 12, 22, 11]" << endl;
    cout << "Buscar: " << iBuscar << endl << endl;
    
    cout << "iteracion\t i\t arreglo[i]\t " << endl;
    int iEncontrado = 0; 
    for (int i = 0; i < 5; i++) {
        int iIteracion = i + 1;
        
        if (aArreglo[i] == iBuscar) {
            cout << iIteracion << "\t\t " << i << "\t " << aArreglo[i] << "\t\t Si" << endl;
            cout << endl << "Elemento encontrado:" << endl;
            cout << "indice: " << i << endl;
            cout << "iteracion: " << iIteracion << endl;
            cout << "contenido: " << aArreglo[i] << endl;
            iEncontrado = 1; 
            break;
        } else {
            cout << iIteracion << "\t\t " << i << "\t " << aArreglo[i] << "\t\t No" << endl;
        }
    }
    if (iEncontrado == 0) {
        cout << endl << "El numero " << iBuscar << " no se encuentra en el arreglo." << endl;
    }
    
    return 0;
}