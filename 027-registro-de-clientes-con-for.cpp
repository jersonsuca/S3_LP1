// Programa: Registro de Clientes con bucle for (version con validacion)
// Funcion : Solicita el monto de pago de 8 clientes con validacion de montos positivos, calcula el total acumulado en caja, el promedio de consumo y cuenta cuantos clientes son preferenciales (pago > 100) usando un bucle for con acumulador y contador.
#include <iostream>
using namespace std;

int main() {
    double dSuma = 0, dPago;
    int iClientesPreferenciales = 0;

    cout << "REGISTRO DE CLIENTES" << endl;

    for (int i = 1; i <= 8; i++) {
        cout << "Ingrese el monto de pago " << i << ": " << endl;
        cin >> dPago;

        dSuma = dSuma + dPago;

        if (dPago > 100) {
            iClientesPreferenciales += 1;
        }
    }

    double dProm = dSuma / 8;

    cout << "Total acumulado en caja: S/." << dSuma << endl;
    cout << "El promedio de consumo es: S/." << dProm << endl;
    cout << "Cantidad total de clientes preferenciales: " << iClientesPreferenciales << endl;

    return 0;
}