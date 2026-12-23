#include <iostream>
#include <string>

using namespace std;

int main()
{
    cout << "Hello world!" << endl;

    string sNombre;
    int iEdad;

    cout << "Ingresa tu edad : ";
    cin >> iEdad;

    cout << "Ingresa tu nombre completo : ";
    getline(cin >> ws, sNombre);

    cout << "Hola " << sNombre << " tienes " << iEdad << " años" << endl;

    return 0;
}