// Programa: Area de una Elipse
// Funcion : Solicita el semieje mayor y el semieje menor de una elipse y calcula su area con la formula A = PI * a * b, mostrando el resultado.
#include <iostream>
using namespace std;

int main() {
    const double kPi = 3.14159265358979;
    double dSemiejeMayor, dSemiejeMenor, dArea;

    cout << "Ingrese el semieje mayor: ";
    cin >> dSemiejeMayor;
    cout << "Ingrese el semieje menor: ";
    cin >> dSemiejeMenor;

    dArea = kPi * dSemiejeMayor * dSemiejeMenor;

    cout << "El area de la elipse es: " << dArea << endl;

    return 0;
}
