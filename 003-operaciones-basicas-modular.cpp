#include <iostream>
using namespace std;

// Variables globales
int iA, iB;

// Prototipos de funciones
void sumar(int, int);
void restar(int, int);
void multiplicar(int, int);
void dividir(int, int);

int main(){
    cout << "Ingrese el numero a : ";
    cin >> iA;
    
    cout << "Ingrese el numero b : ";
    cin >> iB;

    sumar(iA, iB);
    restar(iA, iB);
    multiplicar(iA, iB);
    dividir(iA, iB);

    return 0;
}

void sumar(int iA, int iB){
    cout << "Suma: " << iA + iB << endl;
}

void restar(int iA, int iB){
    cout << "Resta: " << iA - iB << endl;
}

void multiplicar(int iA, int iB){
    cout << "Multiplicacion: " << iA * iB << endl;
}

void dividir(int iA, int iB){
    if (iB == 0)
        cout << "Division:       Error: no se puede dividir entre cero." << endl;
    else
        cout << "Division:       " << (float)iA / iB << endl;
}