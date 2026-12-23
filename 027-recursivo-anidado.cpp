#include <iomanip>
#include <iostream>
#include <sstream>
#include <string>

using namespace std;

int S(int iN) {
    if (iN < 10) {
        return iN;
    }
    return S(S(iN / 10) + (iN % 10));
}

int trazaS(int iN, int &oPaso, const string &sOrigenSuma = "") {
    int iPasoActual = ++oPaso;

    string sLlamada = "S(" + to_string(iN) + ")";
    if (!sOrigenSuma.empty()) {
        sLlamada += " <- " + sOrigenSuma;
    }

    if (iN < 10) {
        string sQueHace = "Devuelve " + to_string(iN);
        cout << left
             << setw(6) << iPasoActual
             << setw(20) << sLlamada
             << setw(10) << "Si"
             << setw(8) << "-"
             << setw(8) << "-"
             << setw(52) << sQueHace
             << iN << "\n";
        return iN;
    }

    int iCociente = iN / 10;
    int iResiduo = iN % 10;

    ostringstream fDesc;
    fDesc << "S(S(" << iCociente << ") + " << iResiduo
         << ") -> primero se resuelve lo de adentro: S(" << iCociente << ")";

    cout << left
         << setw(6) << iPasoActual
         << setw(20) << sLlamada
         << setw(10) << "No"
         << setw(8) << iCociente
         << setw(8) << iResiduo
         << setw(52) << fDesc.str()
         << "Esperar\n";

    int iValInterno = trazaS(iCociente, oPaso, "");

    int iSuma = iValInterno + iResiduo;
    string sEtiqueta = to_string(iValInterno) + " + " + to_string(iResiduo);
    return trazaS(iSuma, oPaso, sEtiqueta);
}

int main() {
    int iN;
    cout << "Ingresa un numero entero positivo: ";
    if (!(cin >> iN) || iN < 0) {
        cout << "Entrada invalida.\n";
        return 1;
    }

    cout << "\nPRUEBA DE ESCRITORIO\n";
    cout << left
         << setw(6) << "Paso"
         << setw(20) << "Llamada"
         << setw(10) << "n < 10?"
         << setw(8) << "n / 10"
         << setw(8) << "n % 10"
         << setw(52) << "Que hace?"
         << "Resultado\n";

    int iPaso = 0;
    int iResultado = trazaS(iN, iPaso);

    cout << "Resultado final de S(" << iN << ") = " << iResultado << " (Pasos: " << iPaso << ")\n";

    return 0;
}