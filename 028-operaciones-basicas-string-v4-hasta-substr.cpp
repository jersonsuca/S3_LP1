#include <iostream>
#include <string>

using namespace std;

int main()
{
    std::cout << "Hello World" << endl;
    string sCorreo = "katerinebaldarrago@unap.edu.pe";

    cout << "Longitud: " << sCorreo.length() << endl;
    cout << "Primer Caracter: " << sCorreo[0] << endl;
    cout << "Ultimo Caracter: " << sCorreo[sCorreo.length() - 1] << endl;

    size_t iPos = sCorreo.find('@');
    if (iPos != string::npos) {
        string sUsuario = sCorreo.substr(0, iPos);
        string sDominio = sCorreo.substr(iPos + 1);
        cout << "Usuario: " << sUsuario << endl;
        cout << "Dominio: " << sDominio << endl;
    }

    return 0;
}