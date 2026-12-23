#include <iostream>

using namespace std;

void hanoi(int iN, char cOrigen, char cAuxiliar, char cDestino) {
    if (iN == 1) {
        cout << "Mover disco 1 de " << cOrigen << " a " << cDestino << endl;
        return;
    }
    hanoi(iN - 1, cOrigen, cDestino, cAuxiliar);
    cout << "Mover disco " << iN << " de " << cOrigen << " a " << cDestino << endl;
    hanoi(iN - 1, cAuxiliar, cOrigen, cDestino);
}

int main() {
    int iN;
    cout << "Ingrese el numero de discos: ";
    cin >> iN;
    hanoi(iN, 'A', 'B', 'C');
    return 0;
}