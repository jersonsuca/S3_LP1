// Programa: Teorema de Pitagoras
// Funcion : Solicita los dos catetos de un triangulo rectangulo y calcula la hipotenusa con la formula hip = sqrt(ca^2 + co^2), mostrando el resultado por pantalla.
#include <iostream>
#include <cmath>
using namespace std;

int main() {
    double dCa, dCo, dHip;

    cout << "Ingrese el cateto ca: ";
    cin >> dCa;
    cout << "Ingrese el cateto co: ";
    cin >> dCo;

    dHip = sqrt(dCa * dCa + dCo * dCo);

    cout << "La hipotenusa es: " << dHip << endl;

    return 0;
}
