// Programa: Clasificacion Basica de Numeros (signo)
// Funcion : Solicita un numero y determina si es positivo, negativo o neutro (cero) usando if/else if/else.
#include <iostream>
using namespace std;

int main() {
    float dNumero;

    cout << "Ingrese un numero: ";
    cin >> dNumero;

    if (dNumero > 0) {
        cout << "El numero es positivo." << endl;
    } else if (dNumero < 0) {
        cout << "El numero es negativo." << endl;
    } else {
        cout << "El numero es neutro." << endl;
    }

    return 0;
}
