// Programa: Area de una Esfera
// Funcion : Solicita el radio de una esfera y calcula su area superficial con la formula A = 4 * PI * r^2, mostrando el resultado por pantalla.
#include <iostream>
using namespace std;

int main() {
    const double kPi = 3.14159265358979;
    double dRadio, dArea;

    cout << "Ingrese el radio de la esfera: ";
    cin >> dRadio;

    dArea = 4 * kPi * dRadio * dRadio;

    cout << "El area de la esfera es: " << dArea << endl;

    return 0;
}
