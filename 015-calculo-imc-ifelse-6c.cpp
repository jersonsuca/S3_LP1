// Programa: Calculo de IMC (version if/else if directo)
// Funcion : Solicita el peso y la altura, calcula el Indice de Masa Corporal y lo clasifica en 6 categorias (Bajo peso, Normal, Sobrepeso, Obesidad I, II y III) usando if/else if encadenados.
#include <iostream>
using namespace std;

int main() {
    float dPeso, dAltura, dImc;

    cout << "Ingrese su peso en kilogramos: ";
    cin >> dPeso;
    cout << "Ingrese su altura en metros: ";
    cin >> dAltura;

    if (dPeso <= 0 || dAltura <= 0) {
        cout << "Error: El peso y la altura deben ser mayores a cero." << endl;
    } else {
        dImc = dPeso / (dAltura * dAltura);
        cout << "Su Indice de Masa Corporal (IMC) es: " << dImc << endl;

        if (dImc < 18.5) {
            cout << "Clasificacion: Bajo peso" << endl;
        }
        else if (dImc >= 18.5 && dImc <= 24.9) {
            cout << "Clasificacion: Peso normal" << endl;
        }
        else if (dImc >= 25 && dImc <= 29.9) {
            cout << "Clasificacion: Sobrepeso" << endl;
        }
        else if (dImc >= 30 && dImc <= 34.9) {
            cout << "Clasificacion: Obesidad Grado I" << endl;
        }
        else if (dImc >= 35 && dImc <= 39.9) {
            cout << "Clasificacion: Obesidad Grado II" << endl;
        }
        else {
            cout << "Clasificacion: Obesidad Grado III" << endl;
        }
    }

    return 0;
}
