#include <iostream>
using namespace std;

int iA, iB;

void calcular(int, int);

int main() {
    cout << "ingrese a: ";
    cin >> iA;
    cout << "ingrese b: ";
    cin >> iB;
    
    calcular(iA, iB);
    
    return 0;
}

void calcular(int iA, int iB){
    cout << "Suma: " << iA + iB << endl;
    cout << "Resta: " << iA - iB << endl;
    cout << "Multiplicacion: " << iA * iB << endl;
    cout << "Division: " << iA / iB << endl;
}