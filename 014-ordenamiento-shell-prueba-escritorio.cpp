// [CORREGIDO] habia una 't' suelta despues de la ultima llave (no compilaba)
#include <iostream>
using namespace std;

// Muestra el arreglo en pantalla
void mostrarArreglo(int aArr[], int iN) {
    for (int i = 0; i < iN; i++) {
        cout << aArr[i] << " ";
    }
    cout << endl;
}

// Ordena el arreglo con el método Shell (inserción con incremento)
void ordenacionShell(int aArr[], int iN) {
    int iPaso = 1;

    for (int iGap = iN / 2; iGap > 0; iGap /= 2) {
        cout << "\n--- Incremento (gap) = " << iGap << " ---" << endl;

        for (int i = iGap; i < iN; i++) {
            int iTemp = aArr[i];
            int j = i;

            while (j >= iGap && aArr[j - iGap] > iTemp) {
                aArr[j] = aArr[j - iGap];   // desplaza
                j -= iGap;
            }
            aArr[j] = iTemp;               // inserta

            cout << "Paso " << iPaso++ << " (i = " << i << "): ";
            mostrarArreglo(aArr, iN);
        }
    }
}

int main() {
    int aArr[] = {64, 25, 12, 22, 11};
    int iN = sizeof(aArr) / sizeof(aArr[0]);

    cout << "Arreglo original: ";
    mostrarArreglo(aArr, iN);

    ordenacionShell(aArr, iN);

    cout << "\nArreglo ordenado: ";
    mostrarArreglo(aArr, iN);

    return 0;
}
