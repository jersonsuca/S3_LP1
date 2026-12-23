// Programa: Ecuacion de Segundo Grado (version completa)
// Funcion : Resuelve una ecuacion cuadratica ax^2 + bx + c = 0, cubriendo todos los casos: a=0 (lineal, infinitas o sin solucion), discriminante > 0 (raices reales distintas), = 0 (raiz doble) y < 0 (raices complejas conjugadas con complex<double>).
#include <iostream>
#include <complex>
#include <cmath>
using namespace std;

int main() {
    double dA, dB, dC;

    cout << "=== Resolucion de ecuaciones de segundo grado (ax^2 + bx + c = 0) ===\n";
    cout << "Ingrese el coeficiente a: ";
    cin >> dA;
    cout << "Ingrese el coeficiente b: ";
    cin >> dB;
    cout << "Ingrese el coeficiente c: ";
    cin >> dC;

    if (dA == 0) {
        if (dB == 0) {
            if (dC == 0)
                cout << "\nCualquier valor de x es solucion (0 = 0).\n";
            else
                cout << "\nNo tiene solucion (ecuacion inconsistente).\n";
        } else {
            double dX = -dC / dB;
            cout << "\nEs una ecuacion lineal. Solucion: x = " << dX << "\n";
        }
        return 0;
    }

    double dDiscriminante = dB * dB - 4 * dA * dC;

    cout << "\nDiscriminante: " << dDiscriminante << "\n";

    if (dDiscriminante > 0) {
        double dX1 = (-dB + sqrt(dDiscriminante)) / (2 * dA);
        double dX2 = (-dB - sqrt(dDiscriminante)) / (2 * dA);
        cout << "Raices reales y distintas:\n";
        cout << "x1 = " << dX1 << "\n";
        cout << "x2 = " << dX2 << "\n";
    } else if (dDiscriminante == 0) {
        double dX = -dB / (2 * dA);
        cout << "Raiz real doble:\n";
        cout << "x = " << dX << "\n";
    } else {
        complex<double> oX1((-dB) / (2 * dA),  sqrt(-dDiscriminante) / (2 * dA));
        complex<double> oX2((-dB) / (2 * dA), -sqrt(-dDiscriminante) / (2 * dA));
        cout << "Raices complejas conjugadas:\n";
        cout << "x1 = " << oX1.real() << " + " << oX1.imag() << "i\n";
        cout << "x2 = " << oX2.real() << " - " << abs(oX2.imag()) << "i\n";
    }

    return 0;
}
