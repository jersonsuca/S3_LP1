// Programa: Datos Personales
// Funcion : Solicita nombre, apellido y edad al usuario y los muestra formateados en pantalla (nombre completo y edad).
#include <iostream>
#include <string>
using namespace std;

int main() {
    string sNombre, sApellido;
    int iEdad;

    cout << "Ingresa tu nombre: ";
    cin >> sNombre;
    cout << "Ingresa tu apellido: ";
    cin >> sApellido;
    cout << "Ingresa tu edad: ";
    cin >> iEdad;

    cout << "Nombre completo: " << sNombre << " " << sApellido << endl;
    cout << "Edad: " << iEdad << " anios" << endl;

    return 0;
}
