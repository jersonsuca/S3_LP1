// Programa: Calculadora de Peaje y Exceso de Carga
// Funcion : Solicita el peso del vehiculo, pase de telepeaje y categoria (auto, autobus, camion), calcula el costo base, aplica 15% de descuento con pase electronico y multa por exceso de peso (camion >= 12 toneladas), mostrando el desglose final.
#include <iostream>
#include <iomanip>
using namespace std;

int main() {
    double dPesoV;
    int iCategoria;
    double dCostoCategoria = 0.0;
    double dDescuentoTelepeaje = 0.0;
    double dMultaPeso = 0.0;
    int iPaseTelepeaje = 0;
    double dTotalPagar = 0.0;

    cout << "CALCULADORA DE PEAJE Y EXCESO DE CARGA" << endl;
    cout << "Ingrese el peso total del vehiculo en toneladas: ";
    cin >> dPesoV;

    if (dPesoV <= 0) {
        cout << "ERROR, el peso del vehiculo debe ser un valor positivo" << endl;
        return 1;
    }

    cout << "Cuenta con pase electronico de telepeaje (1 = Si, 0 = No): " << endl;
    cin >> iPaseTelepeaje;

    cout << "Seleccione la categoria del vehiculo" << endl;
    cout << "1: Auto / camioneta ($3.00)" << endl;
    cout << "2: Autobus ($6.00)" << endl;
    cout << "3: Camion de carga ($10.00)" << endl;
    cout << "OPCION: ";
    cin >> iCategoria;

    switch (iCategoria) {
        case 1: dCostoCategoria = 3.00; break;
        case 2: dCostoCategoria = 6.00; break;
        case 3: dCostoCategoria = 10.00; break;
        default: cout << "ERROR: Opcion de categoria no valida" << endl; return 1;
    }

    if (iCategoria == 3 && dPesoV >= 12) {
        dMultaPeso = (dPesoV - 12) * 2.5;
    }

    if (iPaseTelepeaje == 1) {
        dDescuentoTelepeaje = dCostoCategoria * 0.15;
    }

    dTotalPagar = (dCostoCategoria - dDescuentoTelepeaje) + dMultaPeso;

    cout << fixed << setprecision(2);
    cout << "--------------- Desglose ---------------" << endl;
    cout << "Costo base de la categoria: $" << dCostoCategoria << endl;
    cout << "Descuento aplicado por pase de Telepeaje: $" << dDescuentoTelepeaje << endl;
    cout << "Penalizacion por exceso de peso: $" << dMultaPeso << endl;
    cout << "Monto final a pagar: $" << dTotalPagar << endl;

    return 0;
}
