// [CORREGIDO] variable 'porcentaje' no existe, se usa 'pct' (no compilaba)
#include <iostream>
#include <iomanip>

using namespace std;

int main() {
    float dSueldoBase, dBono, dSueldoNeto, dPct = 0.0;
    int iAntiguedad;

    cout << "MODULO DE AUTENTICACION Y CALCULO DE BONIFICACIONES" << endl;
    cout << "Ingrese el sueldo base del empleado: S/ ";
    cin >> dSueldoBase;
    cout << "Ingrese los anos de antiguedad del empleado: ";
    cin >> iAntiguedad;

    if (iAntiguedad >= 10) 
        dPct = 0.15;
    else if (iAntiguedad >= 5)  
        dPct = 0.10;
    else if (iAntiguedad >= 1) 
        dPct = 0.05;
    else 
        dPct = 0.0;

    dBono = dSueldoBase * dPct;
    dSueldoNeto = dSueldoBase + dBono;
    
    cout << fixed << setprecision(2);
    cout << endl;
    cout << "Sueldo base: S/ " << dSueldoBase << endl;
    cout << "Bono asignado (" << (dPct * 100) << "%): S/ " << dBono << endl;
    cout << "Sueldo neto a cobrar: S/ " << dSueldoNeto << endl;

    return 0;
}