// Programa: Calculo de IMC (version if + switch, 5 categorias)
// Funcion : Solicita peso y estatura, calcula el IMC y lo clasifica en 5 categorias (Bajo peso, Normal, Sobrepeso, Obesidad I y II) usando if/else if para asignar rango y switch para mostrar el resultado.
#include <iostream>
using namespace std;

int main() {
    float dPeso, dEstatura, dImc;
    int iOpcionRango;

    cout << "=== CALCULADORA DE INDICE DE MASA CORPORAL ===" << endl;
    cout << "Ingrese su peso en kg: ";
    cin >> dPeso;
    cout << "Ingrese su estatura en metros: ";
    cin >> dEstatura;

    if (dPeso <= 0 || dEstatura <= 0) {
        cout << "ERROR: El peso y la estatura deben ser mayores a 0." << endl;
    } else {
        dImc = dPeso / (dEstatura * dEstatura);
        cout << "Su IMC es: " << dImc << endl;

        if (dImc < 18.5) iOpcionRango = 1;
        else if (dImc >= 18.5 && dImc <= 24.9) iOpcionRango = 2;
        else if (dImc >= 25 && dImc <= 29.9) iOpcionRango = 3;
        else if (dImc >= 30.0 && dImc <= 34.9) iOpcionRango = 4;
        else iOpcionRango = 5;

        switch (iOpcionRango) {
            case 1: cout << "Bajo peso" << endl; break;
            case 2: cout << "Peso Normal" << endl; break;
            case 3: cout << "Sobrepeso" << endl; break;
            case 4: cout << "Obesidad grado I" << endl; break;
            case 5: cout << "Obesidad de grado II" << endl; break;
            default: cout << "No se pudo clasificar el IMC" << endl; break;
        }
    }

    return 0;
}
