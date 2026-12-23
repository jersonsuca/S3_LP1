// Programa: Mayor de Tres Numeros (version con operadores logicos)
// Funcion : Solicita tres numeros y determina cual es el mayor usando operadores logicos (&&) en una estructura if/else if/else.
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

    if (iA >= iB && iA >= iC)
        cout << "El numero mayor es: " << iA << endl;
    else if (iB >= iA && iB >= iC)
        cout << "El numero mayor es: " << iB << endl;
    else
        cout << "El numero mayor es: " << iC << endl;

    return 0;
}
