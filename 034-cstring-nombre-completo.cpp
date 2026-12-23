#include <iostream>
#include <cstring>
using namespace std;

int main() {
    char aNombre[30];
    char aApellido[30];
    char aCompleto[60];

    cout << "Nombre: ";
    cin.getline(aNombre, 30); // lee hasta 29 caracteres + '\0'
    cout << "Apellido: ";
    cin.getline(aApellido, 30);

    cout << "Tu nombre tiene " << strlen(aNombre) << " letras" << endl;

    strcpy(aCompleto, aNombre);      // completo = nombre
    strcat(aCompleto, " ");          // completo = completo + " "
    strcat(aCompleto, aApellido);     // completo = completo + apellido
    cout << "Nombre completo: " << aCompleto << endl;

    if (strcmp(aNombre, "Edith") == 0)
        cout << "Hola, Edith!" << endl;
    else
        cout << "No eres Edith" << endl;

    return 0;
}
