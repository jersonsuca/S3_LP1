// [CORREGIDO] sobraba un '5' despues de la ultima llave (no compilaba)
// Programa: Control de Pasajes - Empresa de Buses Rapido del Sur
// Funcion : Registra el monto pagado por 10 pasajeros usando un bucle for, calcula el dinero total recaudado (acumulador), cuenta cuantos pasajeros pagaron tarifa completa (S/. 15) con un contador, y muestra el total en caja, el promedio pagado y la cantidad de pasajeros con tarifa completa.
#include <iostream>
using namespace std;

int main() {
    double dSuma = 0, dPago;
    int iTarifaCompleta = 0;

    cout << "EMPRESA DE BUSES RAPIDO DEL SUR" << endl;
    cout << "CONTROL DE PASAJES" << endl;

    for (int i = 1; i <= 10; i++) {
        cout << "Ingrese el monto pagado por el pasajero " << i << ": ";
        cin >> dPago;

        dSuma = dSuma + dPago;

        if (dPago == 15) {
            iTarifaCompleta += 1;
        }
    }

    double dProm = dSuma / 10;

    cout << "\n--- Resumen del viaje ---" << endl;
    cout << "Dinero total acumulado en caja: S/." << dSuma << endl;
    cout << "Costo promedio pagado por pasajero: S/." << dProm << endl;
    cout << "Cantidad total de pasajeros con tarifa completa: " << iTarifaCompleta << endl;

    return 0;
}
