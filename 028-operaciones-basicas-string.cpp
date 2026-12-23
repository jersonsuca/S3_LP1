#include <iostream>
#include <string>

using namespace std;

int main() {
    cout << "OPERACIONES BASICAS" << endl;
    string sCorreo = "liciachurata@unap.edu.pe";
    cout << "Longitud: " << sCorreo.length() << endl;
    cout << "Primer caracter: " << sCorreo[0] << endl;
    cout << "Ultimo caracter: " << sCorreo[sCorreo.length() - 1] << endl;

    size_t iPos = sCorreo.find('@');
    if (iPos != string::npos) {
        string sUsuario = sCorreo.substr(0, iPos);
        string sDominio = sCorreo.substr(iPos + 1);
        cout << "Usuario: " << sUsuario << endl;
        cout << "Dominio: " << sDominio << endl;
    }

    string sSaludo = "Hola";
    sSaludo = sSaludo + ", " + "mundo";
    sSaludo += "!";
    cout << sSaludo << endl;
    
    string sFrase = "Me gusta Python";
    sFrase.replace(sFrase.find("Python"),6, "C++");
    cout << sFrase << endl;
    
    sFrase.insert(9, "mucho ");
    cout << sFrase << endl;
    
    sFrase.erase(9,6);
    cout << sFrase << endl;

    return 0;
}