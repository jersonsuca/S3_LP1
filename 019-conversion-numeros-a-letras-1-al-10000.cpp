// Programa: Conversion de Numeros a Letras (version modular, 1 a 10000)
// Funcion : Convierte numeros del 1 al 10000 a palabras en espanol usando funciones modulares (unidades, decenas, centenas, miles) con switch, y muestra el resultado con un bucle for.
#include <iostream>
#include <string>
using namespace std;

string unidades(int iN) {
    switch (iN) {
        case 1: return "uno";
        case 2: return "dos";
        case 3: return "tres";
        case 4: return "cuatro";
        case 5: return "cinco";
        case 6: return "seis";
        case 7: return "siete";
        case 8: return "ocho";
        case 9: return "nueve";
        default: return "";
    }
}

string decenas(int iN) {
    if (iN < 10) return unidades(iN);
    else if (iN >= 10 && iN < 20) {
        switch (iN) {
            case 10: return "diez";
            case 11: return "once";
            case 12: return "doce";
            case 13: return "trece";
            case 14: return "catorce";
            case 15: return "quince";
            case 16: return "dieciseis";
            case 17: return "diecisiete";
            case 18: return "dieciocho";
            case 19: return "diecinueve";
            default: return "";
        }
    }
    else if (iN >= 20 && iN < 30) {
        if (iN == 20) return "veinte";
        return "veinti" + unidades(iN - 20);
    }
    else {
        int iDIdx = iN / 10;
        int iUIdx = iN % 10;
        string sDecenaStr = "";
        switch (iDIdx) {
            case 3: sDecenaStr = "treinta"; break;
            case 4: sDecenaStr = "cuarenta"; break;
            case 5: sDecenaStr = "cincuenta"; break;
            case 6: sDecenaStr = "sesenta"; break;
            case 7: sDecenaStr = "setenta"; break;
            case 8: sDecenaStr = "ochenta"; break;
            case 9: sDecenaStr = "noventa"; break;
        }
        if (iUIdx == 0) return sDecenaStr;
        return sDecenaStr + " y " + unidades(iUIdx);
    }
}

string centenas(int iN) {
    if (iN == 100) return "cien";
    else if (iN > 100 && iN < 1000) {
        int iCIdx = iN / 100;
        int iResto = iN % 100;
        string sCentenaStr = "";
        switch (iCIdx) {
            case 1: sCentenaStr = "ciento"; break;
            case 2: sCentenaStr = "doscientos"; break;
            case 3: sCentenaStr = "trescientos"; break;
            case 4: sCentenaStr = "cuatrocientos"; break;
            case 5: sCentenaStr = "quinientos"; break;
            case 6: sCentenaStr = "seiscientos"; break;
            case 7: sCentenaStr = "setecientos"; break;
            case 8: sCentenaStr = "ochocientos"; break;
            case 9: sCentenaStr = "novecientos"; break;
        }
        if (iResto == 0) return sCentenaStr;
        return sCentenaStr + " " + decenas(iResto);
    }
    else return decenas(iN);
}

string miles(int iN) {
    if (iN == 1000) return "mil";
    else if (iN > 1000 && iN <= 10000) {
        int iMIdx = iN / 1000;
        int iResto = iN % 1000;
        string sMilesStr = "";
        if (iMIdx == 1) sMilesStr = "mil";
        else if (iMIdx == 10) return "diez mil";
        else sMilesStr = unidades(iMIdx) + " mil";
        if (iResto == 0) return sMilesStr;
        return sMilesStr + " " + centenas(iResto);
    }
    else return centenas(iN);
}

string numeroALetra(int iN) {
    if (iN == 10000) return "diez mil";
    else if (iN >= 1000 && iN < 10000) return miles(iN);
    else if (iN >= 1 && iN < 1000) return centenas(iN);
    else return "Numero fuera de rango";
}

int main() {
    for (int i = 1; i <= 10000; i++) {
        cout << i << ": " << numeroALetra(i) << endl;
    }
    return 0;
}
