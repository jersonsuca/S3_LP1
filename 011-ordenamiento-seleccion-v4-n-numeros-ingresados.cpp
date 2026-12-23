#include <iostream>

using namespace std;

int main() {
    int iN;
	int aArr[100];
    cout << "Cuantos numeros quieres ordenar:  ";
    cin >> iN;

    cout << "Ingresa los numeros:\n";
    for (int i = 0; i < iN; i++) {
        cout << "Numero " << i + 1 << ": ";
        cin >> aArr[i];
    }
    for (int i = 0; i < iN - 1; i++) {
        int iPosMenor = i;

        for (int j = i + 1; j < iN; j++) {
            if (aArr[j] < aArr[iPosMenor]) {
                iPosMenor = j;
            }
        }

        if (iPosMenor != i) {
            int iAux = aArr[i];
            aArr[i] = aArr[iPosMenor];
            aArr[iPosMenor] = iAux;
        }
    }
    cout << "\nEl arreglo ordenado es: ";
    for (int i = 0; i < iN; i++) {
        cout << aArr[i] << " ";
    }
    return 0;
}