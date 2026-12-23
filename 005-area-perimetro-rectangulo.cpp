// Programa: Area y Perimetro de un Rectangulo
// Funcion : Solicita la base y la altura de un rectangulo y calcula su area (base * altura) y su perimetro (2 * (base + altura)), mostrando ambos resultados.
#include <iostream>
using namespace std;

int main() {
    double dBase, dAltura, dArea, dPerimetro;

    cout << "Ingrese la base del rectangulo: ";
    cin >> dBase;
    cout << "Ingrese la altura del rectangulo: ";
    cin >> dAltura;

    dArea = dBase * dAltura;
    dPerimetro = 2 * (dBase + dAltura);

    cout << "El area del rectangulo es: " << dArea << endl;
    cout << "El perimetro del rectangulo es: " << dPerimetro << endl;

    return 0;
}
