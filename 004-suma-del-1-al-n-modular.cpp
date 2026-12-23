#include <iostream>
using namespace std;

int calcularSuma(int iN);

int main() {
    int iTotal = calcularSuma(10);
    cout << "La suma total del 1 al 10 es : " << iTotal << endl;

    return 0;
}

int calcularSuma(int iN) {
    int iSuma = 0, i;
    for (int i = 1; i <= iN; i++){
    	cout << i <<endl;
        iSuma += i;
	}
    return iSuma;
}