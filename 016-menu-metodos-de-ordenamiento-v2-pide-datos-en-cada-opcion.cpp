#include <iostream>
#include <vector>
#include <algorithm>
using namespace std;

void mostrar(vector<int> aA) {
    cout << "[ ";
    for (int iX : aA) cout << iX << " ";
    cout << "]\n";
}

void seleccion(vector<int>& aA) {
    int iN = aA.size();

    for (int i = 0; i < iN - 1; i++) {
        int iM = i;
        cout << "\nPasada " << i + 1 << endl;

        for (int j = i + 1; j < iN; j++) {
            cout << aA[j] << " < " << aA[iM] << "? ";
            if (aA[j] < aA[iM]) {
                iM = j;
                cout << "Si, nuevo menor\n";
            } else cout << "No\n";
        }

        if (iM != i) {
            cout << "Intercambio datos[" << i << "] con datos[" << iM << "]\n";
            swap(aA[i], aA[iM]);
        }

        mostrar(aA);
    }
}

void burbuja(vector<int>& aA) {
    int iN = aA.size();

    for (int i = 0; i < iN - 1; i++) {
        bool bCambio = false;
        cout << "\nPasada " << i + 1 << endl;

        for (int j = 0; j < iN - 1 - i; j++) {
            cout << aA[j] << " > " << aA[j + 1] << "? ";

            if (aA[j] > aA[j + 1]) {
                swap(aA[j], aA[j + 1]);
                bCambio = true;
                cout << "Si, intercambio\n";
            } else cout << "No\n";

            mostrar(aA);
        }

        if (!bCambio) break;
    }
}

void insercion(vector<int>& aA) {
    for (int i = 1; i < (int)aA.size(); i++) {
        int iTemp = aA[i], j = i;

        cout << "\nPasada " << i << " (temp = " << iTemp << ")\n";

        while (j > 0 && aA[j - 1] > iTemp) {
            cout << aA[j - 1] << " > " << iTemp << ", desplaza\n";
            aA[j] = aA[j - 1];
            j--;
            mostrar(aA);
        }

        aA[j] = iTemp;
        cout << "Inserta en posicion " << j << ": ";
        mostrar(aA);
    }
}

void shell(vector<int>& aA) {
    int iN = aA.size();

    for (int iGap = iN / 2; iGap > 0; iGap /= 2) {
        cout << "\nIncremento = " << iGap << endl;

        for (int i = iGap; i < iN; i++) {
            int iTemp = aA[i], j = i;

            cout << "\ni = " << i << " (temp = " << iTemp << ")\n";

            while (j >= iGap && aA[j - iGap] > iTemp) {
                cout << aA[j - iGap] << " > " << iTemp << ", desplaza\n";
                aA[j] = aA[j - iGap];
                j -= iGap;
                mostrar(aA);
            }

            aA[j] = iTemp;
            cout << "Inserta en posicion " << j << ": ";
            mostrar(aA);
        }
    }
}

int particion(vector<int>& aA, int iInicio, int iFin) {
    int iPivote = aA[iFin], i = iInicio - 1;

    cout << "\nTramo [" << iInicio << ".." << iFin
         << "], pivote = " << iPivote << ", i = " << i << endl;

    for (int j = iInicio; j < iFin; j++) {
        cout << "j = " << j << ": " << aA[j]
             << " <= " << iPivote << "? ";

        if (aA[j] <= iPivote) {
            i++;
            if (i != j) {
                swap(aA[i], aA[j]);
                cout << "Si, intercambio\n";
            } else cout << "Si, sin intercambio\n";
        } else cout << "No\n";

        mostrar(aA);
    }

    int iP = i + 1;
    cout << "P = i + 1 = " << iP << endl;

    swap(aA[iP], aA[iFin]);

    cout << "Pivote en posicion definitiva: ";
    mostrar(aA);

    return iP;
}

void quickSort(vector<int>& aA, int iInicio, int iFin) {
    if (iInicio < iFin) {
        int iP = particion(aA, iInicio, iFin);
        quickSort(aA, iInicio, iP - 1);
        quickSort(aA, iP + 1, iFin);
    }
}

int main() {
    int iOp, iN;

    do {
        cout << "\n========== MENU DE ORDENAMIENTO ==========\n";
        cout << "1. Por seleccion\n";
        cout << "2. Burbuja\n";
        cout << "3. Por insercion\n";
        cout << "4. Por insercion con incremento (Shell)\n";
        cout << "5. Ordenamiento rapido (Quick Sort)\n";
        cout << "0. Salir\n";
        cout << "==========================================\n";
        cout << "Elija el metodo: ";
        cin >> iOp;

        if (iOp == 0) {
            cout << "\nPrograma finalizado.\n";
            break;
        }

        if (iOp < 1 || iOp > 5) {
            cout << "\nOpcion incorrecta.\n";
            continue;
        }

        cout << "\nIngrese la cantidad de elementos: ";
        cin >> iN;

        if (iN <= 0) {
            cout << "Cantidad no valida.\n";
            continue;
        }

        vector<int> aA(iN);

        cout << "\nIngrese los datos del arreglo:\n";

        for (int i = 0; i < iN; i++) {
            cout << "datos[" << i << "] = ";
            cin >> aA[i];
        }

        cout << "\nArreglo inicial: ";
        mostrar(aA);

        cout << "\nPRUEBA DE ESCRITORIO\n";

        switch (iOp) {
            case 1: seleccion(aA); break;
            case 2: burbuja(aA); break;
            case 3: insercion(aA); break;
            case 4: shell(aA); break;
            case 5: quickSort(aA, 0, iN - 1); break;
        }

        cout << "\n========== RESULTADO FINAL ==========\n";
        mostrar(aA);

    } while (true);

    return 0;
}
