#include <iostream>
#include <fstream>
#include <string>

using namespace std;

int main()
{
    cout << "Hello world!" << endl;

    ofstream fSalida("notas.txt");
    if (!fSalida) {
        cout << "No se pudo crear el archivo" << endl;
        return 1;
    }

    fSalida << "Lidia 20" << endl;
    fSalida << "Juan Carlos 19" << endl;
    fSalida << "Leo 16" << endl;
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