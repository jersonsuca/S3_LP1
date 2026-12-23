// Programa: Area del Circulo
// Funcion : Solicita el radio de un circulo y calcula su area con la formula PI * radio^2, mostrando el resultado por pantalla.
#include <iostream>
using namespace std;

int main() {
    const double kPi = 3.14159265358979;
    double dRadio, dArea;

    cout << "Ingrese el radio del circulo: ";
    cin >> dRadio;

    dArea = kPi * dRadio * dRadio;

    cout << "El area del circulo es: " << dArea << endl;

    return 0;
}
