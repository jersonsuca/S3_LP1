#include <iostream>

using namespace std;

long long esc(int iN) {
    if (iN == 1) {
        return 1;
    }
    if (iN == 2) {
        return 2;
    }
    return esc(iN - 1) + esc(iN - 2);
}

int main() {
    int iN;
    cout << "Ingresa el valor de n: ";
    cin >> iN;

    if (iN <= 0) {
        cout << "Por favor, ingresa un numero entero positivo." << endl;
        return 1;
    }

    cout << "Resultado: " << esc(iN) << endl;
    return 0;
}