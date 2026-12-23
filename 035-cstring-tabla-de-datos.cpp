#include <iostream>
#include <cstring>
using namespace std;

int main() {
    char aNombre[30];
    char aApellidoPaterno[30];
    char aApellidoMaterno[30];
    double dNota;
    int iEdad;

    cout << "Nombre: ";
    cin.getline(aNombre, 30);

    cout << "Apellido paterno: ";
    cin.getline(aApellidoPaterno, 30);

    cout << "Apellido materno: ";
    cin.getline(aApellidoMaterno, 30);

    cout << "Nota: ";
    cin >> dNota;

 	cout << "Edad: ";
    cin >> iEdad;
    
    cout << "\nNombre\t\tPaterno\t\tMaterno\t\tNota\t\tEdad\n";
    cout << aNombre << "\t" << aApellidoPaterno << "\t" << aApellidoMaterno << "\t" << dNota << "\t\t" << iEdad << "\n";

    return 0;
}