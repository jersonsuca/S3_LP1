// Programa: Hipotenusa de un Triangulo (version con math.h y pow)
// Funcion : Solicita los dos catetos de un triangulo rectangulo y calcula la hipotenusa usando la libreria math.h y la funcion pow para elevar al cuadrado, aplicando el Teorema de Pitagoras.
#include <iostream>
#include <math.h>
using namespace std;

int main() {
    float dA, dB, dH;

    cout << "Sistema de calculo de hipotenusa de un triangulo rectangulo!" << endl;
    cout << "Ingrese el valor del cateto a: ";
    cin >> dA;
    cout << "Ingrese el valor del cateto b: ";
    cin >> dB;

    dH = sqrt(pow(dA, 2) + pow(dB, 2));

    cout << "La Hipotenusa es: " << dH << endl;

    return 0;
}
