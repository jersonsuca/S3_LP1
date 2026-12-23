#include <iostream>
#include <fstream>
#include <string>
using namespace std;

int main() {
    ifstream fEntrada("datos.txt");
    string sLinea;
    if (!fEntrada) {
        cout << "Error";
        return 1;
    }
    while (getline(fEntrada, sLinea)) {
        cout << sLinea << endl;
    }
    fEntrada.close();

    return 0;
}