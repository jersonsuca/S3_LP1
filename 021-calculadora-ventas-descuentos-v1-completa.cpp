// Programa: Sistema de Ventas y Descuentos
// Funcion : Solicita el monto de compra y el tipo de cliente (Regular 5%, Miembro 10%, VIP 20%), aplica un 5% adicional si el monto supera 200, y muestra el desglose del descuento y el monto final a pagar.
#include <iostream>
#include <iomanip>
using namespace std;

int main() {
    double dMontoOriginal;
    int iTipodecliente;
    double dDescuentoPorcentaje = 0.0;
    double dDescuentoAdicional = 0.0;
    double dPorcentajeTotal = 0.0;
    double dMontoDescuento = 0.0;
    double dMontoFinal = 0.0;

    cout << "Sistema de ventas y descuentos" << endl;
    cout << "Ingrese el monto total de la compra S/. ";
    cin >> dMontoOriginal;

    if (dMontoOriginal <= 0) {
        cout << "ERROR, el monto debe ser un valor positivo" << endl;
        return 1;
    }

    cout << "Seleccione el tipo de cliente" << endl;
    cout << "1: Cliente regular" << endl;
    cout << "2: Cliente miembro" << endl;
    cout << "3: Cliente VIP" << endl;
    cout << "OPCION: ";
    cin >> iTipodecliente;

    switch (iTipodecliente) {
        case 1: dDescuentoPorcentaje = 0.05; break;
        case 2: dDescuentoPorcentaje = 0.10; break;
        case 3: dDescuentoPorcentaje = 0.20; break;
        default: cout << "ERROR: Opcion del cliente no valida" << endl; return 1;
    }

    if (dMontoOriginal > 200.00) dDescuentoAdicional = 0.05;

    dPorcentajeTotal = dDescuentoPorcentaje + dDescuentoAdicional;
    dMontoDescuento = dMontoOriginal * dPorcentajeTotal;
    dMontoFinal = dMontoOriginal - dMontoDescuento;

    cout << fixed << setprecision(2);
    cout << "Monto original: S/. " << dMontoOriginal << endl;
    cout << "Descuento total aplicado: " << (dPorcentajeTotal * 100) << "%" << endl;
    cout << "Monto de descuento: S/. " << dMontoDescuento << endl;
    cout << "Monto final a pagar: S/. " << dMontoFinal << endl;

    return 0;
}
