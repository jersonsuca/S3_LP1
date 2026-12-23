#include <iostream>
#include <fstream>
using namespace std;

int main() {
    ofstream fSalida("datoswii.txt", ios::app);
    if (!fSalida) {
        cout << "Error";
        return 1;
    }
    fSalida << "Katerine Angela" << endl;
    fSalida.close();

    return 0;
}