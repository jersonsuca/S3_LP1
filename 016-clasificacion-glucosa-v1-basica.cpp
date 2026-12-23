// Programa: Clasificacion de Glucosa (version basica)
// Funcion : Solicita el nivel de glucosa en sangre (mg/dL) y lo clasifica en 4 categorias (Hipoglucemia, Normal, Prediabetes, Posible Diabetes) usando if/else if para asignar la categoria y switch para mostrarla.
#include <iostream>
using namespace std;

int main() {
    float dGlucosa;
    int iCategoria;

    cout << "Ingrese el nivel de glucosa en sangre (mg/dL): ";
    cin >> dGlucosa;

    if (dGlucosa < 70) iCategoria = 1;
    else if (dGlucosa < 100) iCategoria = 2;
    else if (dGlucosa < 126) iCategoria = 3;
    else iCategoria = 4;

    switch (iCategoria) {
        case 1: cout << "\nResultado: HIPOGLUCEMIA" << endl; break;
        case 2: cout << "\nResultado: GLUCOSA NORMAL" << endl; break;
        case 3: cout << "\nResultado: GLUCOSA ELEVADA / PREDIABETES" << endl; break;
        case 4: cout << "\nResultado: POSIBLE DIABETES" << endl; break;
        default: cout << "Categoria no valida." << endl;
    }

    return 0;
}
