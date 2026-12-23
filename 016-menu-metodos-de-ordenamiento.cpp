#include <iostream>
#include <vector>
using namespace std;

// ---------- Utilidades ----------
void mostrar(const vector<int> &aV) {
    cout << "[";
    for (size_t k = 0; k < aV.size(); k++) {
        cout << aV[k];
        if (k + 1 < aV.size()) cout << ", ";
    }
    cout << "]";
}

void intercambiar(int &oA, int &oB) {
    int iAux = oA;
    oA = oB;
    oB = iAux;
}

vector<int> ingresarDatos() {
    int iN;
    do {
        cout << "Cantidad de valores (minimo 2): ";
        cin >> iN;
    } while (iN < 2);
    vector<int> aV(iN);
    for (int i = 0; i < iN; i++) {
        cout << "  Valor [" << i << "]: ";
        cin >> aV[i];
    }
    return aV;
}

// ---------- 1. Seleccion ----------
void seleccion(vector<int> aD) {
    int iN = aD.size();
    cout << "\n=== ORDENAMIENTO POR SELECCION ===\n";
    cout << "Arreglo inicial: "; mostrar(aD); cout << endl;
    for (int i = 0; i < iN - 1; i++) {
        int iMenor = i;
        cout << "\nPasada " << i + 1 << ": posicion i = " << i
             << ", menor = datos[" << iMenor << "] = " << aD[iMenor] << endl;
        for (int j = i + 1; j < iN; j++) {
            cout << "   j = " << j << " : " << aD[j] << " < " << aD[iMenor] << "? ";
            if (aD[j] < aD[iMenor]) {
                iMenor = j;
                cout << "Si -> nuevo menor en posicion " << iMenor << endl;
            } else {
                cout << "No" << endl;
            }
        }
        if (iMenor != i) {
            cout << "   Intercambio datos[" << i << "] <-> datos[" << iMenor << "]: "
                 << aD[i] << " <-> " << aD[iMenor] << endl;
            intercambiar(aD[i], aD[iMenor]);
        } else {
            cout << "   El menor ya esta en su posicion, sin intercambio" << endl;
        }
        cout << "   Resultado: "; mostrar(aD); cout << endl;
    }
    cout << "\nArreglo ordenado: "; mostrar(aD); cout << endl;
}

// ---------- 2. Burbuja ----------
void burbuja(vector<int> aD) {
    int iN = aD.size();
    cout << "\n=== ORDENAMIENTO BURBUJA ===\n";
    cout << "Arreglo inicial: "; mostrar(aD); cout << endl;
    for (int iPasada = 1; iPasada < iN; iPasada++) {
        cout << "\nPasada " << iPasada << ":" << endl;
        bool bHuboCambio = false;
        for (int j = 0; j < iN - iPasada; j++) {
            cout << "   j = " << j << " : " << aD[j] << " > " << aD[j + 1] << "? ";
            if (aD[j] > aD[j + 1]) {
                cout << "Si -> intercambio datos[" << j << "] <-> datos[" << j + 1 << "]" << endl;
                intercambiar(aD[j], aD[j + 1]);
                bHuboCambio = true;
            } else {
                cout << "No" << endl;
            }
        }
        cout << "   Resultado: "; mostrar(aD); cout << endl;
        if (!bHuboCambio) {
            cout << "   No hubo intercambios, el arreglo ya esta ordenado." << endl;
            break;
        }
    }
    cout << "\nArreglo ordenado: "; mostrar(aD); cout << endl;
}

// ---------- 3. Insercion ----------
void insercion(vector<int> aD) {
    int iN = aD.size();
    cout << "\n=== ORDENAMIENTO POR INSERCION ===\n";
    cout << "Arreglo inicial: "; mostrar(aD); cout << endl;
    for (int i = 1; i < iN; i++) {
        int iClave = aD[i];
        int j = i - 1;
        cout << "\nPasada " << i << ": clave = datos[" << i << "] = " << iClave << endl;
        while (j >= 0) {
            cout << "   j = " << j << " : " << aD[j] << " > " << iClave << "? ";
            if (aD[j] > iClave) {
                cout << "Si -> desplazo " << aD[j] << " a la posicion " << j + 1 << endl;
                aD[j + 1] = aD[j];
                j--;
            } else {
                cout << "No" << endl;
                break;
            }
        }
        aD[j + 1] = iClave;
        cout << "   Inserto " << iClave << " en la posicion " << j + 1 << endl;
        cout << "   Resultado: "; mostrar(aD); cout << endl;
    }
    cout << "\nArreglo ordenado: "; mostrar(aD); cout << endl;
}

// ---------- 4. Insercion con incremento (Shell) ----------
void insercionIncremento(vector<int> aD) {
    int iN = aD.size();
    cout << "\n=== ORDENAMIENTO POR INSERCION CON INCREMENTO (SHELL) ===\n";
    cout << "Arreglo inicial: "; mostrar(aD); cout << endl;
    int iRonda = 0;
    for (int iInc = iN / 2; iInc > 0; iInc /= 2) {
        iRonda++;
        cout << "\n--- Ronda " << iRonda << ": incremento = " << iInc << " ---" << endl;
        for (int i = iInc; i < iN; i++) {
            int iClave = aD[i];
            int j = i;
            cout << "  i = " << i << ": clave = " << iClave << endl;
            while (j >= iInc) {
                cout << "     comparo datos[" << j - iInc << "] = " << aD[j - iInc]
                     << " > " << iClave << "? ";
                if (aD[j - iInc] > iClave) {
                    cout << "Si -> desplazo " << aD[j - iInc] << " a la posicion " << j << endl;
                    aD[j] = aD[j - iInc];
                    j -= iInc;
                } else {
                    cout << "No" << endl;
                    break;
                }
            }
            aD[j] = iClave;
            cout << "     Inserto " << iClave << " en la posicion " << j << " -> ";
            mostrar(aD); cout << endl;
        }
        cout << "  Resultado de la ronda: "; mostrar(aD); cout << endl;
    }
    cout << "\nArreglo ordenado: "; mostrar(aD); cout << endl;
}

// ---------- 5. Quick sort ----------
int iContadorParticion = 0;

int particion(vector<int> &aD, int iInicio, int iFin) {
    iContadorParticion++;
    int iPivote = aD[iFin];
    int i = iInicio - 1;
    cout << "\nParticion " << iContadorParticion << ": tramo [" << iInicio << ".." << iFin
         << "], pivote = " << iPivote << ", i = " << i << endl;
    for (int j = iInicio; j < iFin; j++) {
        cout << "   j = " << j << " : " << aD[j] << " <= " << iPivote << "? ";
        if (aD[j] <= iPivote) {
            i++;
            intercambiar(aD[i], aD[j]);
            cout << "Si -> i = " << i << ", intercambio datos[" << i << "] <-> datos[" << j << "]" << endl;
        } else {
            cout << "No" << endl;
        }
    }
    int iP = i + 1;
    cout << "\n   P = i + 1 => P = " << i << "+1 = " << iP
         << ", intercambio datos[" << iP << "] <-> datos[" << iFin << "]" << endl;
    cout << "   " << aD[iP] << " <-> " << aD[iFin] << endl;
    intercambiar(aD[iP], aD[iFin]);
    cout << "   Resultado: "; mostrar(aD); cout << endl;
    return iP;
}

void quickSort(vector<int> &aD, int iInicio, int iFin) {
    if (iInicio < iFin) {
        int iP = particion(aD, iInicio, iFin);
        quickSort(aD, iInicio, iP - 1);
        quickSort(aD, iP + 1, iFin);
    }
}

void quick(vector<int> aD) {
    cout << "\n=== ORDENAMIENTO RAPIDO (QUICK SORT) ===\n";
    cout << "Arreglo inicial: "; mostrar(aD); cout << endl;
    iContadorParticion = 0;
    quickSort(aD, 0, aD.size() - 1);
    cout << "\nArreglo ordenado: "; mostrar(aD); cout << endl;
}

// ---------- Menu ----------
int main() {
    vector<int> aDatos = ingresarDatos();
    int iOp;
    do {
        cout << "\n========== MENU DE ORDENAMIENTO ==========\n";
        cout << "Datos actuales: "; mostrar(aDatos); cout << endl;
        cout << "1. Ordenamiento por seleccion\n";
        cout << "2. Ordenamiento burbuja\n";
        cout << "3. Ordenamiento por insercion\n";
        cout << "4. Ordenamiento por insercion con incremento\n";
        cout << "5. Ordenamiento rapido (Quick Sort)\n";
        cout << "6. Ingresar nuevos valores\n";
        cout << "0. Salir\n";
        cout << "Elija una opcion: ";
        cin >> iOp;
        switch (iOp) {
            case 1: seleccion(aDatos); break;
            case 2: burbuja(aDatos); break;
            case 3: insercion(aDatos); break;
            case 4: insercionIncremento(aDatos); break;
            case 5: quick(aDatos); break;
            case 6: aDatos = ingresarDatos(); break;
            case 0: cout << "Fin del programa." << endl; break;
            default: cout << "Opcion no valida." << endl;
        }
    } while (iOp != 0);
    return 0;
}