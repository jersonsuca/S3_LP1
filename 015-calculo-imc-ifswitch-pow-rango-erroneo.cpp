// Programa: Calculo de IMC (version con if + switch, pow, rango corregido)
// Funcion : Solicita el peso y la estatura, calcula el IMC usando pow, lo clasifica en 5 categorias (Bajo peso, Normal, Sobrepeso, Obesidad I y II) mediante if/else if para asignar rango y switch para mostrar el diagnostico.
#include <iostream>
#include <cmath>
using namespace std;

int main() {
    float dPeso, dEstatura, kImc;
    int iOpcionRango;

    cout << "Calculo del Indice de masa corporal" << endl;
    cout << "Ingrese su peso (kg): ";
    cin >> dPeso;
    cout << "Ingrese su talla (m): ";
    cin >> dEstatura;

    if (dPeso <= 0 || dEstatura <= 0) {
        cout << "\nError: el peso y estatura deben ser mayores a cero\n" << endl;
    }
    else {
        kImc = dPeso / pow(dEstatura, 2);

        if (kImc < 18.5) iOpcionRango = 1;
        else if (kImc >= 18.5 && kImc <= 24.9) iOpcionRango = 2;
        else if (kImc >= 25.00 && kImc <= 29.9) iOpcionRango = 3;
        else if (kImc >= 30.00 && kImc <= 34.9) iOpcionRango = 4;
        else iOpcionRango = 5;

        cout << "Su Indice de masa corporal calculado es: " << kImc << " kg/m2" << endl;
        cout << "\nDiagnostico: ";

        switch (iOpcionRango) {
            case 1: cout << "Bajo peso" << endl; break;
            case 2: cout << "Peso normal" << endl; break;
            case 3: cout << "Sobrepeso" << endl; break;
            case 4: cout << "Obesidad grado 1" << endl; break;
            case 5: cout << "Obesidad grado 2" << endl; break;
            default: cout << "No se pudo clasificar el IMC" << endl; break;
        }
    }

    return 0;
}
