// Programa: Promedio de Notas con bucle for
// Funcion : Solicita la cantidad de notas a promediar, lee cada nota con un bucle for y calcula el promedio dividiendo la suma entre el numero de notas.
#include <iostream>
using namespace std;

int main() {
    int iSuma = 0,iNota=0,iN;

    cout << "PROMEDIO DE NOTAS" << endl;
    cout << "Leer n notas" << endl;
    cin >> iN;

    for (int i = 1; i <= iN; i++) {
    	cout << "Ingrese la nota " << i << ": "<<endl;
    	cin >> iNota;
        iSuma = iSuma + iNota;
    }

    cout << "La suma de notas es: " << iSuma << endl;
	cout << "El promedio de notas es: " << iSuma/iN << endl;

    return 0;
}