// Programa: Control de Calidad de Botellas
// Funcion : Solicita el peso de 8 botellas, valida que sean mayores a 0 (saltando los invalidos con continue), calcula la suma, el promedio (dividiendo entre los validos), el peso maximo, el peso minimo y cuenta cuantas botellas tienen bajo peso (< 490 gramos) usando un bucle for con acumulador, contador y max/min.
#include <iostream>
using namespace std;

int main() {
    double kMax = 0, kMin = 999, dSuma = 0, dProm = 0, dP = 0;
    int kBajop = 0, iValidos = 0;

    cout << "CONTROL DE CALIDAD EN PLANTA INDUSTRIAL" << endl;

    for (int i = 1; i <= 8; i++) {
        cout << "Ingrese el peso de la botella " << i << ": ";
        cin >> dP;

        if (dP <= 0) {
            cout << "El peso ingresado debe ser mayor a 0" << endl;
            continue;
        }

        dSuma = dSuma + dP;
        iValidos++;

        if (dP > kMax) kMax = dP;
        if (dP < kMin) kMin = dP;
        if (dP < 490) kBajop += 1;
    }

    if (iValidos > 0) {
        dProm = dSuma / iValidos;
    } else {
        dProm = 0;
    }

    cout << "Suma total de pesos: " << dSuma << endl;
    cout << "Promedio de pesos: " << dProm << endl;
    cout << "Peso minimo: " << kMin << endl;
    cout << "Peso maximo: " << kMax << endl;
    cout << "Total de botellas con bajo peso: " << kBajop << endl;

    return 0;
}