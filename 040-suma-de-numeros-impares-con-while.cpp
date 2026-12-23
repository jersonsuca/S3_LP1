#include <iostream>
using namespace std;

int main() {
    int iContador = 1;
    int iSuma = 0; 

    while(iContador <= 10) {
        cout << "Numero: " << iContador << endl;
        if (iContador%2 != 0)
		iSuma = iSuma + iContador; 
        iContador = iContador + 1;
    }

    cout << "La suma total  de los numeros pares es: " << iSuma << endl;

    return 0;
}