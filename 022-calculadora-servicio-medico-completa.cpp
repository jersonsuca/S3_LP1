// Programa: Calculadora de Triaje y Costos de Consulta Medica (version completa)
// Funcion : Calcula el costo de una consulta segun el servicio (Medicina General, Pediatria, Cardiologia, Traumatologia), aplica 25% de descuento a mayores de 65 anios y 20% de recargo en horario nocturno, advirtiendo si un adulto intenta atenderse en Pediatria.
#include <iostream>
#include <iomanip>
using namespace std;

int main() {
    int iEdad, iTipoServicio, iHorarioNocturno = 0;
    double dCostoServicio = 0.0;
    double dDescuentoAdultoMayor = 0.0;
    double dRecargoNocturno = 0.0;
    double dTotalPagar = 0.0;

    cout << "CALCULADORA DE TRIAJE Y COSTOS DE CONSULTA MEDICA" << endl;
    cout << "Ingrese su edad: ";
    cin >> iEdad;

    cout << "Es horario de emergencia nocturna? (1 = Si, 0 = No): " << endl;
    cin >> iHorarioNocturno;

    if (iEdad <= 0) {
        cout << "ERROR, la edad debe ser un valor positivo" << endl;
        return 1;
    }

    cout << "Seleccione el tipo de servicio" << endl;
    cout << "1: Medicina General ($30.00)" << endl;
    cout << "2: Pediatria ($45.00)" << endl;
    cout << "3: Cardiologia ($70.00)" << endl;
    cout << "4: Traumatologia ($60.00)" << endl;
    cout << "OPCION: ";
    cin >> iTipoServicio;

    switch (iTipoServicio) {
        case 1: dCostoServicio = 30.00; break;
        case 2: dCostoServicio = 45.00; break;
        case 3: dCostoServicio = 70.00; break;
        case 4: dCostoServicio = 60.00; break;
        default: cout << "ERROR: Opcion del servicio no valida" << endl; return 1;
    }

    if (iTipoServicio == 2 && iEdad >= 18) {
        cout << "El paciente tiene 18 anos o mas, debe ser atendido en Medicina General." << endl;
    }

    if (iEdad >= 65) dDescuentoAdultoMayor = dCostoServicio * 0.25;
    if (iHorarioNocturno == 1) dRecargoNocturno = dCostoServicio * 0.20;

    dTotalPagar = (dCostoServicio - dDescuentoAdultoMayor) + dRecargoNocturno;

    cout << fixed << setprecision(2);
    cout << "Costo del servicio: $" << dCostoServicio << endl;
    cout << "Descuento aplicado: $" << dDescuentoAdultoMayor << endl;
    cout << "Recargo nocturno: $" << dRecargoNocturno << endl;
    cout << "Monto final a pagar: $" << dTotalPagar << endl;

    return 0;
}
