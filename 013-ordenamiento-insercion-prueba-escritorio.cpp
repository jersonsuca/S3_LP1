#include <iostream>
using namespace std;

// Muestra el arreglo
void imprimirArreglo(int aArr[], int iN) {
    for (int i = 0; i < iN; i++)
        cout << aArr[i] << " ";
    cout << endl;
}

// Ordenación por inserción con prueba de escritorio
void ordenacionInsercion(int aArr[], int iN) {
    int iTotalDesplazamientos = 0;

    for (int i = 1; i < iN; i++) {
        int iClave = aArr[i];
        int j = i - 1;
        int iPaso = 1;

        cout << "PASADA " << i << ": i = " << i
             << ", clave = " << iClave << ", j = " << j << endl;

        // Desplaza los elementos mayores que la clave
        while (j >= 0 && aArr[j] > iClave) {
            cout << "  Paso " << iPaso << ": j = " << j << " -> "
                 << aArr[j] << " > " << iClave << " (verdadero) -> arr["
                 << j + 1 << "] = arr[" << j << "] -> ";
            aArr[j + 1] = aArr[j];
            j--;
            iPaso++;
            iTotalDesplazamientos++;
            imprimirArreglo(aArr, iN);
        }

        // Motivo por el que terminó el while
        if (j >= 0)
            cout << "  Paso " << iPaso << ": j = " << j << " -> "
                 << aArr[j] << " > " << iClave << " (falso) -> sale del while" << endl;
        else
            cout << "  Paso " << iPaso << ": j = -1 -> sale del while" << endl;

        // Inserta la clave en su posición
        aArr[j + 1] = iClave;
        cout << "  Insercion: arr[" << j + 1 << "] = " << iClave << endl;
        cout << "  Resultado: ";
        imprimirArreglo(aArr, iN);
        cout << endl;
    }

    cout << "Total de desplazamientos: " << iTotalDesplazamientos << endl;
}

int main() {
    int aDatos[] = {64, 25, 12, 22, 11};
    int iN = sizeof(aDatos) / sizeof(aDatos[0]);

    cout << "Arreglo original: ";
    imprimirArreglo(aDatos, iN);
    cout << endl;

    ordenacionInsercion(aDatos, iN);

    cout << "\nArreglo ordenado: ";
    imprimirArreglo(aDatos, iN);

    return 0;
}