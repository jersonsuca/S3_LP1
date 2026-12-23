// Programa: Ecuacion de Segundo Grado (version basica)
// Funcion : Solicita los coeficientes a, b y c de una ecuacion cuadratica, calcula el discriminante y muestra las raices reales (d > 0), raiz doble (d = 0) o complejas (d < 0).
#include <iostream>
#include <cmath>
using namespace std;

int main() {
    float dA, dB, dC, dD, dX1, dX2, dPtR, dPtI;

    cout << "Ingrese el valor de a: ";
    cin >> dA;
    cout << "Ingrese el valor de b: ";
    cin >> dB;
    cout << "Ingrese el valor de c: ";
    cin >> dC;

    dD = (dB * dB) - (4 * dA * dC);

    if (dD > 0) {
        dX1 = (-dB + sqrt(dD)) / (2 * dA);
        dX2 = (-dB - sqrt(dD)) / (2 * dA);
        cout << "\nLas raices son reales y diferentes:" << endl;
        cout << "x1 = " << dX1 << endl;
        cout << "x2 = " << dX2 << endl;
    } else if (dD == 0) {
        dX1 = -dB / (2 * dA);
        cout << "\nLa raiz es real y doble (x1 = x2):" << endl;
        cout << "x1 = x2 = " << dX1 << endl;
    } else {
        dPtR = -dB / (2 * dA);
        dPtI = sqrt(-dD) / (2 * dA);
        cout << "\nLas raices son complejas:" << endl;
        cout << "x1 = " << dPtR << " + " << dPtI << "i" << endl;
        cout << "x2 = " << dPtR << " - " << dPtI << "i" << endl;
    }

    return 0;
}
