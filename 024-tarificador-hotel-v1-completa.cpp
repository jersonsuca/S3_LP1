// Programa: Tarificador de Reservas de Hotel
// Funcion : Calcula el costo total de una reserva segun noches de estadia, numero de huespedes, plan de alimentacion y tipo de habitacion, aplicando recargo por huespedes adicionales y 12% de descuento por estadias mayores a 5 noches, mostrando un desglose detallado.
#include <iostream>
#include <iomanip>
using namespace std;

int main() {
    int iNoches = 0, iHues = 0, iTipohabitacion = 0, iPlan = 0;
    double dCostoCategoria = 0.0, dDescuento = 0.0, dMultahues = 0.0, dPlancom = 0.0;
    double dTotalPagar = 0.0, dTotalfinal = 0.0;

    cout << "TARIFICADOR DE RESERVAS DE HOTEL" << endl;
    cout << "Ingrese el numero de noches de estadia: ";
    cin >> iNoches;

    if (iNoches <= 0) {
        cout << "ERROR, el numero de noches debe ser un valor positivo" << endl;
        return 1;
    }

    cout << "Ingrese el numero de huespedes: ";
    cin >> iHues;

    if (iHues < 1) {
        cout << "ERROR, el numero de huespedes debe ser al menos 1" << endl;
        return 1;
    }

    cout << "Plan de alimentacion (1 = Solo desayuno, 2 = Pension Completa): " << endl;
    cin >> iPlan;

    if (iPlan != 1 && iPlan != 2) {
        cout << "ERROR: plan de alimentacion no valido" << endl;
        return 1;
    }

    cout << "Seleccione el tipo de habitacion" << endl;
    cout << "1: Habitacion Estandar (S/.50.00 por noche)" << endl;
    cout << "2: Habitacion Doble (S/.80.00 por noche)" << endl;
    cout << "3: Suite Ejecutiva (S/.140.00 por noche)" << endl;
    cout << "OPCION: ";
    cin >> iTipohabitacion;

    switch (iTipohabitacion) {
        case 1: dCostoCategoria = 50.00; break;
        case 2: dCostoCategoria = 80.00; break;
        case 3: dCostoCategoria = 140.00; break;
        default: cout << "ERROR: tipo de habitacion no valida" << endl; return 1;
    }

    if (iTipohabitacion == 1 && iHues > 1) dMultahues = (iHues - 1) * 15;
    if (iTipohabitacion == 2 && iHues > 2) dMultahues = (iHues - 2) * 15;
    if (iTipohabitacion == 3 && iHues > 3) dMultahues = (iHues - 3) * 15;

    if (iPlan == 2) dPlancom = 25 * iHues;

    dTotalPagar = ((dCostoCategoria + dPlancom) + dMultahues) * iNoches;

    if (iNoches > 5) dDescuento = dTotalPagar * 0.12;

    dTotalfinal = dTotalPagar - dDescuento;

    cout << fixed << setprecision(2);
    cout << "--------------- Desglose ---------------" << endl;

    if (iTipohabitacion == 1) cout << "Tipo de habitacion : Habitacion Estandar " << endl;
    if (iTipohabitacion == 2) cout << "Tipo de habitacion : Habitacion Doble " << endl;
    if (iTipohabitacion == 3) cout << "Tipo de habitacion : Suite Ejecutiva " << endl;

    cout << "Subtotal de alojamiento: S/." << dCostoCategoria * iNoches << endl;

    if (iTipohabitacion == 1 && iHues > 1) cout << "Recargo por huespedes adicionales: S/." << dMultahues * iNoches << endl;
    if (iTipohabitacion == 2 && iHues > 2) cout << "Recargo por huespedes adicionales: S/." << dMultahues * iNoches << endl;
    if (iTipohabitacion == 3 && iHues > 3) cout << "Recargo por huespedes adicionales: S/." << dMultahues * iNoches << endl;

    cout << "Costo de alimentacion: S/." << dPlancom * iNoches << endl;

    if (iNoches > 5) {
        cout << "Descuento por estadia larga: S/." << dDescuento << endl;
        cout << "Monto total a pagar: S/." << dTotalfinal << endl;
    } else {
        cout << "Monto total a pagar: S/." << dTotalPagar << endl;
    }

    return 0;
}
