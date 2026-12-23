// Programa: Calculo del IGV de un Producto
// Funcion : Solicita el precio base de un producto y calcula el IGV (18%) y el precio final con IGV incluido, mostrando ambos resultados.
#include <iostream>
using namespace std;

int main() {
    const double kIgv = 0.18;
    double dPrecioBase, dIgv, dPrecioFinal;

    cout << "Ingrese el precio base del producto: ";
    cin >> dPrecioBase;

    dIgv = dPrecioBase * kIgv;
    dPrecioFinal = dPrecioBase + dIgv;

    cout << "El IGV (18%) es: " << dIgv << endl;
    cout << "El precio final con IGV es: " << dPrecioFinal << endl;

    return 0;
}
