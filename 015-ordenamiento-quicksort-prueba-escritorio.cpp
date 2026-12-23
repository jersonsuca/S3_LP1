#include <iostream>
using namespace std;

int iContador = 0; // numero de particion

void mostrar(int aDatos[], int iN) {
    cout << "[";
    for (int k = 0; k < iN; k++) {
        cout << aDatos[k];
        if (k < iN - 1) cout << ",";
    }
    cout << "]";
}

void intercambiar(int &oA, int &oB) {
    int iAux = oA;
    oA = oB;
    oB = iAux;
}

// Particion (Lomuto): el pivote es el ultimo elemento del tramo
int particion(int aDatos[], int iN, int iInicio, int iFin) {
    iContador++;
    int iPivote = aDatos[iFin];
    int i = iInicio - 1;

    cout << "\nParticion " << iContador << ": tramo [" << iInicio << ".." << iFin
         << "], pivote = " << iPivote << ", i = " << i << endl;

    for (int j = iInicio; j < iFin; j++) {
        cout << "   j = " << j << " : " << aDatos[j] << " <= " << iPivote << "? ";
        if (aDatos[j] <= iPivote) {
            i++;
            intercambiar(aDatos[i], aDatos[j]);
            cout << "Si -> i = " << i << ", intercambio datos[" << i << "] <-> datos[" << j << "]" << endl;
        } else {
            cout << "No" << endl;
        }
    }

    int iP = i + 1;
    cout << "\n   P = i + 1 => P = " << i << "+1 = " << iP
         << ", intercambio datos[" << iP << "] <-> datos[" << iFin << "]" << endl;
    cout << "   " << aDatos[iP] << " <-> " << aDatos[iFin] << endl;
    intercambiar(aDatos[iP], aDatos[iFin]);

    cout << "   Resultado : ";
    mostrar(aDatos, iN);
    cout << endl;

    return iP;
}

void quickSort(int aDatos[], int iN, int iInicio, int iFin) {
    if (iInicio < iFin) {
        int iP = particion(aDatos, iN, iInicio, iFin);
        quickSort(aDatos, iN, iInicio, iP - 1);  // sublista izquierda
        quickSort(aDatos, iN, iP + 1, iFin);     // sublista derecha
    }
}

int main() {
    int aDatos[] = {64, 25, 12, 22, 11};
    int iN = sizeof(aDatos) / sizeof(aDatos[0]);

    cout << "Arreglo original: ";
    mostrar(aDatos, iN);
    cout << endl;

    quickSort(aDatos, iN, 0, iN - 1);

    cout << "\nArreglo ordenado: ";
    mostrar(aDatos, iN);
    cout << endl;

    return 0;
}