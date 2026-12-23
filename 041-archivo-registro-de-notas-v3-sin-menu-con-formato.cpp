#include <iostream>
#include <fstream>
#include <string>
#include <iomanip>

using namespace std;

int main() {
    int iCantidad;
    cout << "Cuantos registros deseas guardar?: ";
    cin >> iCantidad;
    cin.ignore();

    ofstream fArchivo("notas.txt");
    if (!fArchivo) {
        cout << "No se pudo abrir el archivo" << endl;
        return 1;
    }

    string sNombres, sAPaterno, sAMaterno;
    int iEdad;
    double dNota;

    // Escribimos la cabecera alineada en notas.txt
    fArchivo << left << setw(15) << "Nombres"
            << left << setw(15) << "A. paterno"
            << left << setw(15) << "A. Materno"
            << left << setw(8)  << "Edad"
            << left << setw(8)  << "Nota" << endl;
    fArchivo << "-------------------------------------------------------------" << endl;

    for (int i = 1; i <= iCantidad; i++) {
        cout << "\n--- Registro " << i << " ---" << endl;
        cout << "Nombres: ";
        getline(cin, sNombres);
        cout << "A. paterno: ";
        getline(cin, sAPaterno);
        cout << "A. Materno: ";
        getline(cin, sAMaterno);
        cout << "Edad: ";
        cin >> iEdad;
        cout << "Nota: ";
        cin >> dNota;
        cin.ignore();

        fArchivo << left << setw(15) << sNombres
                << left << setw(15) << sAPaterno
                << left << setw(15) << sAMaterno
                << left << setw(8)  << iEdad
                << left << setw(8)  << dNota << endl;
    }

    fArchivo.close();

    // Leer e imprimir en consola tal como quedo guardado en notas.txt
    ifstream fLectura("notas.txt");
    if (!fLectura) {
        cout << "No se pudo abrir el archivo" << endl;
        return 1;
    }

    string sLinea;
    cout << "\n--- Contenido guardado en notas.txt ---\n" << endl;
    while (getline(fLectura, sLinea)) {
        cout << sLinea << endl;
    }

    fLectura.close();
    return 0;
}