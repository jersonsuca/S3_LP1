// Programa: Clasificador de Glucosa en Sangre (version por tipo de medicion)
// Funcion : Solicita el tipo de medicion (ayunas, aleatoria o postprandial) y el nivel de glucosa, y lo clasifica con rangos distintos para cada tipo usando switch externo e if/else if internos, mostrando el resultado al final.
#include <iostream>
#include <string>
using namespace std;

int main() {
    double dGlucosa;
    int iOpcion;
    string sTipoTexto, sResultado;

    cout << "=== Clasificador de Glucosa en Sangre ===\n\n";
    cout << "Tipo de medicion:\n";
    cout << "1. En ayunas\n";
    cout << "2. Aleatoria\n";
    cout << "3. Postprandial (2h despues de comer)\n";
    cout << "Seleccione una opcion: ";
    cin >> iOpcion;

    cout << "Ingrese el valor de glucosa (mg/dL): ";
    cin >> dGlucosa;

    switch (iOpcion) {
        case 1:
            sTipoTexto = "Ayunas";
            if (dGlucosa < 70) sResultado = "Hipoglucemia";
            else if (dGlucosa <= 99) sResultado = "Normal";
            else if (dGlucosa >= 100 && dGlucosa <= 125) sResultado = "Prediabetes (glucosa en ayunas alterada)";
            else sResultado = "Diabetes";
            break;

        case 2:
            sTipoTexto = "Aleatoria";
            if (dGlucosa < 70) sResultado = "Hipoglucemia";
            else if (dGlucosa <= 139) sResultado = "Normal";
            else if (dGlucosa >= 140 && dGlucosa <= 199) sResultado = "Riesgo elevado / posible prediabetes";
            else sResultado = "Diabetes (requiere confirmacion)";
            break;

        case 3:
            sTipoTexto = "Postprandial";
            if (dGlucosa < 70) sResultado = "Hipoglucemia";
            else if (dGlucosa <= 139) sResultado = "Normal";
            else if (dGlucosa >= 140 && dGlucosa <= 199) sResultado = "Prediabetes (intolerancia a la glucosa)";
            else sResultado = "Diabetes";
            break;

        default:
            cout << "Opcion invalida.\n";
            return 1;
    }

    cout << "\n--- Resultado ---\n";
    cout << "Tipo de medicion: " << sTipoTexto << "\n";
    cout << "Glucosa: " << dGlucosa << " mg/dL\n";
    cout << "Clasificacion: " << sResultado << "\n";
    cout << "\nNota: Rangos de referencia generales, no sustituyen diagnostico medico.\n";

    return 0;
}
