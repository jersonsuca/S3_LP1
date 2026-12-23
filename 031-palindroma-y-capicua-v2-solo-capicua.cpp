#include <iostream>
#include <string>

using namespace std;

int main() {
    string sNumero, sLimpia = "", sInvertida = "";
    cout << "Escriba un numero: ";
    getline(cin, sNumero);

    for (int i = 0; i < sNumero.length(); i++) {
        if (sNumero[i] != ' ') {
            sLimpia += sNumero[i];
        }
    }

    for (int i = sLimpia.length() - 1; i >= 0; i--) {
        sInvertida += sLimpia[i];
    }

    if (sLimpia == sInvertida && sLimpia != "") {
        cout << "Es capicua" << endl;
    } else {
        cout << "No es capicua" << endl;
    }

    return 0;
}