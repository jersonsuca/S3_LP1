// Programa: Mayor de Tres Numeros (version con if anidados y >=)
// Funcion : Solicita tres numeros y determina cual es el mayor usando if anidados con comparaciones >=, manejando correctamente los empates.
#include <iostream>
using namespace std;

int main() {
    int iA, iB, iC;

    cout << "Ingrese el valor de A" << endl;
    cin >> iA;
    cout << "Ingrese el valor de B" << endl;
    cin >> iB;
    cout << "Ingrese el valor de C" << endl;
    cin >> iC;

    if (iA >= iB) {
        if (iA >= iC) {
            cout << "El numero mayor es: " << iA << endl;
        } else {
            cout << "El numero mayor es: " << iC << endl;
        }
    }
    else if (iB >= iC) {
        cout << "El numero mayor es: " << iB << endl;
    }
    else {
        cout << "El numero mayor es: " << iC << endl;
    }

    return 0;
}
