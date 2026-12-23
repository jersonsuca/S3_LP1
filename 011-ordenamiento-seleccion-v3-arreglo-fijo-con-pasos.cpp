#include <iostream>

using namespace std;

int main() {
    int aArr[] = {8, 3, 6, 2, 5};
    int iN = sizeof(aArr) / sizeof(aArr[0]);

    cout << "ORDENAMIENTO POR SELECCION (SELECTION SORT) " << endl;
    cout << "Arreglo original: ";
    for (int i = 0; i < iN; i++) {
        cout << aArr[i] << " ";
    }

    for (int i = 0; i < iN - 1; i++) {
        int iMinIndex = i;
        for (int j = i + 1; j < iN; j++) {
            if (aArr[j] < aArr[iMinIndex]) {
                iMinIndex = j;
            }
        }

        if (iMinIndex != i) {
            int iAux = aArr[i];
            aArr[i] = aArr[iMinIndex];
            aArr[iMinIndex] = iAux;
        }

        cout << "\nPaso " << (i + 1) << ": ";
        for (int k = 0; k < iN; k++) {
            cout << aArr[k] << " ";
        }
        cout << endl;
    }

    cout << "Arreglo ordenado: ";
    for (int i = 0; i < iN; i++) {
        cout << aArr[i] << " ";
    }
    cout << endl;

    return 0;
}