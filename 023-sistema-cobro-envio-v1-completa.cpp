// Programa: Sistema de Cobro de Envio
// Funcion : Calcula el costo de envio de un paquete segun zona de destino (local, nacional, Sudamerica, internacional), peso en kg, tipo de entrega (express o normal) y tipo de cliente (corporativo o particular), aplicando 25% de recargo express, 12 de multa por exceso de peso (>15 kg) y 10% de descuento corporativo, mostrando la boleta final.
#include <iostream>
#include <iomanip>
using namespace std;

int main() {
    int iZona, iEntrega, iCliente;
    float dPeso;
    double dDescuentop = 0.0, dRecargop = 0.0, dMulta = 0.0, dMontoi;

    cout << "SISTEMA DE COBRO DE ENVIO" << endl;
    cout << "Ingrese la zona de destino " << endl;
    cout << "\n 1: Local/Urbana($5.00)" << endl;
    cout << "\n 2: Nacional($10.00)" << endl;
    cout << "\n 3: America del Sur($20.00)" << endl;
    cout << "\n 4: Internacional/Resto del mundo($35.00)" << endl;
    cin >> iZona;

    cout << "Ingrese el peso total del paquete en kilogramos" << endl;
    cin >> dPeso;

    if (dPeso <= 0 || dPeso > 50) {
        cout << "ERROR: El peso del paquete no debe de ser menor a cero (kg) o mayor a 50 (kg) ";
        return 1;
    }
    else {
        cout << "Tipo de entrega Express/Prioritaria (1,si o 0,no)" << endl;
        cin >> iEntrega;
        cout << "Tipo de cliente: (1,Corporativo/frecuente o 0,Particular) " << endl;
        cin >> iCliente;

        if (iEntrega == 1) dRecargop = 0.25;
        if (dPeso > 15) dMulta = 12;
        if (iCliente == 1) dDescuentop = 0.10;

        switch (iZona) {
            case 1: dMontoi = 5; break;
            case 2: dMontoi = 10; break;
            case 3: dMontoi = 20; break;
            case 4: dMontoi = 35; break;
            default: cout << "ERROR: Zona del destino no valido" << endl; return 1;
        }

        double dRecargof = dMontoi * dRecargop;
        double dMultaf = dMulta + dRecargof;
        double dMontosf = dMontoi + dRecargof;
        double dDescuentof = dMontosf * dDescuentop;
        double dMontof = dMontosf - dDescuentof;

        cout << fixed << setprecision(2);
        cout << "\n Boleta de Tarifa de envio" << endl;
        cout << "Codigo de zona elegida: " << iZona << endl;
        cout << "Costo base por peso: " << dMontoi << endl;
        cout << "Multas por exceso de peso: " << dMulta << endl;
        cout << "Recargo express: " << dRecargof << endl;
        cout << "Descuento corporativo: " << dDescuentof << endl;
        cout << "Monto Final: " << dMontof << endl;
    }

    return 0;
}
