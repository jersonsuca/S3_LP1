#include <iostream>
#include <iomanip>
using namespace std;

float obtenerPorcentaje(int iAntiguedad) {
    if (iAntiguedad >= 10) return 0.15;
    if (iAntiguedad >= 5)  return 0.10;
    if (iAntiguedad >= 1)  return 0.05;
    return 0.0;
}

int main() {
    float dSueldoBase, dPct, dBono;
    int iAntiguedad;

    cout << "MODULO DE AUTENTICACION Y CALCULO DE BONIFICACIONES" << endl;
    cout << "Ingrese el sueldo base del empleado: S/ ";
    cin >> dSueldoBase;
    cout << "Ingrese los anos de antiguedad del empleado: ";
    cin >> iAntiguedad;

    dPct = obtenerPorcentaje(iAntiguedad);
    dBono = dSueldoBase * dPct;

    cout << fixed << setprecision(2) << endl;
    cout << "Sueldo base: S/ " << dSueldoBase << endl;
    cout << "Bono asignado (" << (dPct * 100) << "%): S/ " << dBono << endl;
    cout << "Sueldo neto a cobrar: S/ " << dSueldoBase + dBono << endl;

    return 0;
}