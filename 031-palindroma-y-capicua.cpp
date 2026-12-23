#include <iostream>
#include <string>
#include <vector>
#include <cctype>
#include <algorithm>

using namespace std;

bool esPalindromoTexto(const string& sTexto) {
    string sLimpio;

    for (unsigned char oC : sTexto) {
        if (isalnum(oC)) {
            sLimpio += static_cast<char>(tolower(oC));
        }
    }

    string sInvertido = sLimpio;
    reverse(sInvertido.begin(), sInvertido.end());

    return !sLimpio.empty() && sLimpio == sInvertido;
}

bool esNumeroCapicua(const string& sDigitos) {
    if (sDigitos.empty()) return false;
    string sInv = sDigitos;
    reverse(sInv.begin(), sInv.end());
    return sDigitos == sInv;
}

vector<string> obtenerCapicuas(const string& sTexto) {
    vector<string> aCapicuas;
    string sActual;

    for (unsigned char oC : sTexto) {
        if (isdigit(oC)) {
            sActual += static_cast<char>(oC);
        } else {
            if (!sActual.empty()) {
                if (esNumeroCapicua(sActual)) {
                    aCapicuas.push_back(sActual);
                }
                sActual.clear();
            }
        }
    }

    // Revisar si el texto terminó con un número
    if (!sActual.empty() && esNumeroCapicua(sActual)) {
        aCapicuas.push_back(sActual);
    }

    return aCapicuas;
}

int main() {
    string sTexto;
    cout << "Escriba un texto (puede incluir palabras y numeros): ";
    getline(cin, sTexto);

    if (esPalindromoTexto(sTexto)) {
        cout << "El texto completo ES un palindromo.\n";
    } else {
        cout << "El texto completo NO es un palindromo.\n";
    }

    vector<string> aCapicuas = obtenerCapicuas(sTexto);
    if (!aCapicuas.empty()) {
        cout << "Numeros capicua encontrados: ";
        for (size_t i = 0; i < aCapicuas.size(); ++i) {
            cout << aCapicuas[i] << (i + 1 < aCapicuas.size() ? ", " : "\n");
        }
    } else {
        cout << "No se encontraron numeros capicua.\n";
    }

    return 0;
}