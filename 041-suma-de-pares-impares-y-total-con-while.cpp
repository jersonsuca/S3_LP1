#include <iostream>
using namespace std;

int main() {
    int iContador = 1;
    int iSumapar = 0; 
    int iSumaimpar = 0;
    int iSuma = 0;

    while(iContador <= 10) {
        cout << "Numero: " << iContador << endl;
        if (iContador%2 != 0)
		iSumaimpar = iSumaimpar + iContador; 
		if (iContador%2 == 0)
		iSumapar = iSumapar + iContador;
		iSuma = iSuma + iContador;
        iContador = iContador + 1;
    }

    cout << "La suma total  de los numeros pares es: " << iSumapar << endl;
    cout << "La suma total  de los numeros impares es: " << iSumaimpar << endl;
    cout << "La suma total  de los numeros es: " << iSuma << endl;

    return 0;
}