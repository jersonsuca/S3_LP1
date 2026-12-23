// [CORREGIDO] 'P LO' debia ser 'PAR' (no compilaba)
// Programa: Clasificacion de Numeros Enteros
// Funcion : Solicita 10 numeros enteros, calcula su suma y cuenta cuantos son pares, impares y nulos usando un bucle for con acumulador y contadores multiples.
#include <iostream>
using namespace std;

int main() {
    double dSuma = 0;
    int kNulo=0, kPar=0, kImpar=0, iN=0;

    cout << "NUMEROS PARES E IMPARES" << endl;
    
    for (int i = 1; i <= 10; i++) {
    	cout << "Ingrese el numero " << i << ": "<<endl;
    	cin >> iN;
        dSuma = dSuma + iN;
        
        if (iN == 0) {
            kNulo += 1;
        }
        
        if (iN%2 == 0) {
            kPar += 1;
        }
        
        if (iN%2 == 1) {
            kImpar += 1;
        }
    }
    

    cout << "Suma total de numeros : " << dSuma << endl;         
	cout << "Total de numeros pares : " << kPar << endl;
	cout << "Total de numeros impares : " << kImpar << endl;
	cout << "Total de numeros nulos : " << kNulo << endl;

    return 0;
}