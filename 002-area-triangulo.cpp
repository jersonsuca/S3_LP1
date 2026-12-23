// Programa: Area de un Triangulo
// Funcion : Solicita la base y la altura de un triangulo y calcula su area con la formula (base * altura) / 2, mostrando el resultado por pantalla.
#include <iostream>
using namespace std;

int main() {
    float dBase, dAltura, dArea;

    cout << "Sistema de calculo de area de un triangulo" << endl;
    cout << "Ingrese la base: ";
    cin >> dBase;
    cout << "Ingrese la altura: ";
    cin >> dAltura;

    dArea = (dBase * dAltura) / 2;

    cout << "El area del triangulo es: " << dArea << endl;

    return 0;
}
