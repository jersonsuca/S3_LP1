#include <iostream>
#include <fstream>
using namespace std;

int main() {
    ofstream fSalida("datos.txt");
    if (!fSalida) {
        cout << "Error";
        return 1;
    }
    fSalida << "Hola mundo" << endl;
    fSalida.close();

    return 0;
}