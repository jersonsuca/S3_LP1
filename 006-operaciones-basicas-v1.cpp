// Programa: Operaciones Basicas
// Funcion : Solicita dos numeros y realiza las cuatro operaciones basicas (suma, resta, multiplicacion y division), validando que no se divida entre cero.
#include <iostream>
using namespace std;

int main() {
    float dNum1, dNum2, dSuma, dResta, dMultiplicacion, dDivision;

    cout << "Sistema de operaciones basicas" << endl;
    cout << "Ingresa el primer numero: ";
    cin >> dNum1;
    cout << "Ingresa el segundo numero: ";
    cin >> dNum2;

    dSuma = dNum1 + dNum2;
    dResta = dNum1 - dNum2;
    dMultiplicacion = dNum1 * dNum2;

    cout << "\nEl resultado de la suma es: " << dSuma << endl;
    cout << "El resultado de la resta es: " << dResta << endl;
    cout << "El resultado de la multiplicacion es: " << dMultiplicacion << endl;

    if (dNum2 != 0) {
        dDivision = dNum1 / dNum2;
        cout << "El resultado de la division es: " << dDivision << endl;
    } else {
        cout << "El resultado de la division es: No se puede dividir entre cero" << endl;
    }

    return 0;
}
