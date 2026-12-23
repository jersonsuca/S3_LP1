#include <iostream>
#include <fstream>
#include <string>
using namespace std;

int main() {
    ofstream fSalida("notas.txt");
    if (!fSalida) {
        cout << "No se pudo crear el archivo" << endl;
        return 1;
    }

    fSalida << "Licia 20" << endl;
    fSalida << "Juan Carlos 19" << endl;
    fSalida << "Jose 15" << endl;
    fSalida.close();

    // Leer el archivo linea por linea
    ifstream fEntrada("notas.txt");
    string sLinea;
    if (!fEntrada) {
        cout << "No se pudo abrir el archivo" << endl;
        return 1;
    }

    while (getline(fEntrada, sLinea)) {
        cout << sLinea << endl;
    }
    fEntrada.close();

    return 0;
}