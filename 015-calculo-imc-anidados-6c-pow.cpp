// Programa: Calculo de IMC (version con if/else anidados y pow)
// Funcion : Solicita el peso y la estatura, calcula el IMC usando pow, y lo clasifica en 6 categorias (Bajo peso, Normal, Sobrepeso, Obesidad I, II y III) mediante if/else anidados en cascada.
#include <iostream>
#include <cmath>
using namespace std;

int main() {
    float dPeso, dEstatura, kImc;

    cout << "Ingrese su peso (kg): ";
    cin >> dPeso;
    cout << "Ingrese su estatura (m): ";
    cin >> dEstatura;

    if (dPeso <= 0 || dEstatura <= 0) {
        cout << "\nLos datos no pueden tomar valores negativos o cero\n";
    }
    else {
        kImc = dPeso / pow(dEstatura, 2);

        if (kImc < 18.5) {
            cout << "\nEl sujeto pertenece a la categoria de bajo peso\n";
        }
        else {
            if (kImc >= 18.5 && kImc <= 24.9) {
                cout << "\nEl sujeto pertenece a la categoria de peso normal\n";
            }
            else {
                if (kImc >= 25.0 && kImc <= 29.9) {
                    cout << "\nEl sujeto pertenece a la categoria de sobrepeso\n";
                }
                else {
                    if (kImc >= 30.0 && kImc <= 34.9) {
                        cout << "\nEl sujeto pertenece a la categoria de Obesidad grado I\n";
                    }
                    else {
                        if (kImc >= 35.0 && kImc <= 39.9) {
                            cout << "\nEl sujeto pertenece a la categoria de Obesidad grado II\n";
                        }
                        else {
                            cout << "\nEl sujeto pertenece a la categoria de Obesidad grado III\n";
                        }
                    }
                }
            }
        }
    }

    return 0;
}
