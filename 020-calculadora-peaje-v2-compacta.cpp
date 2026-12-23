// Programa: Sistema de Cobro de Peaje (version compacta)
// Funcion : Calcula el cobro de peaje segun categoria del vehiculo (auto, autobus, camion), peso en toneladas y pase electronico de telepeaje, aplicando 15% de descuento con pase y multa por exceso de peso (camion >= 12 toneladas).
#include <iostream>
#include <iomanip>
using namespace std;

int main() {
    int iVehiculo, iPase;
    float dPeso;
    double dDescuentop = 0.0;
    double dMulta = 0.0;
    double dMontoi;

    cout << "SISTEMA DE COBRO DE PEAJE" << endl;
    cout << "Ingrese la categoria del vehiculo " << endl;
    cout << "\n 1: Auto/Camioneta($3.00)" << endl;
    cout << "\n 2: Autobus($6.00)" << endl;
    cout << "\n 3: Camion de carga($10.00)" << endl;
    cin >> iVehiculo;

    cout << "Ingrese el peso total del vehiculo en toneladas" << endl;
    cin >> dPeso;

    if (dPeso <= 0) {
        cout << "ERROR: El peso del vehiculo ingresado debe de ser mayor a cero ";
        return 1;
    }
    else {
        cout << "Cuenta con pase electronico (Telepeaje)? (1,si o 0,no)" << endl;
        cin >> iPase;

        if (iPase == 1) dDescuentop = 0.15;
        if (iVehiculo == 3 && dPeso >= 12) dMulta = (dPeso - 12) * 2.5;

        switch (iVehiculo) {
            case 1: dMontoi = 3; break;
            case 2: dMontoi = 6; break;
            case 3: dMontoi = 10; break;
            default: cout << "ERROR: Codigo del servicio no valido" << endl; return 1;
        }

        double dDescuentof = dMontoi * dDescuentop;
        double dMontof = dMontoi - dDescuentof + dMulta;

        cout << fixed << setprecision(2);
        cout << "\n Boleta de Peaje" << endl;
        cout << "Monto Original: " << dMontoi << endl;
        cout << "Descuento total: " << dDescuentof << endl;
        cout << "Multas por exceso de peso: " << dMulta << endl;
        cout << "Monto Final: " << dMontof << endl;
    }

    return 0;
}
