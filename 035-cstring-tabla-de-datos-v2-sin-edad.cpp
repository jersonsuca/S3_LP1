// [CORREGIDO] las variables 'nom', 'pat' y 'mat' no existian; se usan nombre, apPaterno y apMaterno (no compilaba)
#include <iostream>
#include <cstring>
using namespace std;

int main() {
    char aNombre[30];
    char aApPaterno[30];
    char aApMaterno[30];
    double dNota;

    cout << "Nombre: ";
    cin.getline(aNombre, 30);

    cout << "Apellido paterno: ";
    cin.getline(aApPaterno, 30);

    cout << "Apellido materno: ";
    cin.getline(aApMaterno, 30);

    cout << "Nota: ";
    cin >> dNota;

    cout << "\nNombre\t\tPaterno\t\tMaterno\t\tNota\n";
    cout << aNombre << "\t\t" << aApPaterno << "\t\t" << aApMaterno << "\t\t" << dNota << "\n";

    return 0;
}