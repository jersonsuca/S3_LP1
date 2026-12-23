#include <iostream>
#include <string>

using namespace std;

int main() {
    string sFrase, sLimpia = "", sInvertida = "";
    cout << "Escriba una frase: ";
    getline(cin, sFrase);

    for (int i = 0; i < sFrase.length(); i++) {
        if (sFrase[i] != ' ') {
            sLimpia += tolower(sFrase[i]);
        }
    }

    for (int i = sLimpia.length() - 1; i >= 0; i--) {
        sInvertida += sLimpia[i];
    }

    if (sLimpia == sInvertida) {
        cout << "Es palindroma" << endl;
    } else {
        cout << "No es palindroma" << endl;
    }

    return 0;
}