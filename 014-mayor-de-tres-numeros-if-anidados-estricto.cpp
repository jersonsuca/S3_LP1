// Programa: Mayor de Tres Numeros (version con if anidados y >)
// Funcion : Solicita tres numeros y determina cual es el mayor usando if anidados con comparaciones estrictas (>), mostrando el resultado por pantalla.
#include <iostream>
using namespace std;

int main() {
    int iA, iB, iC;

    cout << "Ingrese el valor de A: ";
    cin >> iA;
    cout << "Ingrese el valor de B: ";
    cin >> iB;
    cout << "Ingrese el valor de C: ";
    cin >> iC;

    if (iA >= iB) {
        if (iA >= iC) {
            cout << "El numero mayor es: " << iA << endl;
        } else {
            cout << "El numero mayor es: " << iC << endl;
        }
    }
    else {
        if (iC >= iB) {
            cout << "El numero mayor es: " << iC << endl;
        } else {
            cout << "El numero mayor es: " << iB << endl;
        }
    }

    return 0;
}
