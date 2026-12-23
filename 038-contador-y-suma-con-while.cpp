#include <iostream>
using namespace std;

int main() {
    int iContador = 1;
    int iSuma = 0; 

    while(iContador <= 10) {
        cout << "Numero: " << iContador << endl;
        iSuma = iSuma + iContador; 
        iContador = iContador + 1;
    }

    cout << "La suma total es: " << iSuma << endl;

    return 0;
}