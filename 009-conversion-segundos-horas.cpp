// Programa: Conversion de Segundos a Horas, Minutos y Segundos
// Funcion : Solicita una cantidad de segundos y los convierte a horas, minutos y segundos restantes, mostrando el resultado desglosado.
#include <iostream>
using namespace std;

int main() {
    int iSegundosTotales, iHoras, iMinutos, iSegundos;

    cout << "Ingrese la cantidad de segundos: ";
    cin >> iSegundosTotales;

    iHoras = iSegundosTotales / 3600;
    iMinutos = (iSegundosTotales % 3600) / 60;
    iSegundos = iSegundosTotales % 60;

    cout << "Equivale a: " << iHoras << " horas, "
         << iMinutos << " minutos y "
         << iSegundos << " segundos" << endl;

    return 0;
}
