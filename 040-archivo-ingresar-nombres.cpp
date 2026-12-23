#include <iostream>
#include <fstream>
#include <string>

using namespace std;

int main() {
    int iCantidad;
    cout << "Cuantos nombres deseas ingresar?: ";
    cin >> iCantidad;
    cin.ignore(); 

    ofstream fSalida("notas.txt");
    if (!fSalida) {
        cout << "No se pudo crear el archivo" << endl;
        return 1;
    }

    string sNombre;
    for (int i = 1; i <= iCantidad; i++) {
        cout << "Nombre " << i << ": ";
        getline(cin, sNombre);
        fSalida << sNombre << endl;
    }
    fSalida.close();

    ifstream fEntrada("notas.txt");
    if (!fEntrada) {
        cout << "No se pudo abrir el archivo" << endl;
        return 1;
    }

    string sLinea;
    int iNumLin = 1;
    
    while (getline(fEntrada, sLinea)) {
        cout << "Linea " << iNumLin << ": " << sLinea << endl;
        iNumLin++;
    }
    fEntrada.close();

    return 0;
}