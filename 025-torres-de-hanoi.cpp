
#include <iostream>
using namespace std;

void Hanoi(int iN, char cA, char cB, char cC) {
    if (iN == 1) {
        cout << "Mover disco 1 de " << cA
             << " hacia " << cC << endl;
    }
    else {
        Hanoi(iN - 1, cA, cC, cB);

        cout << "Mover disco " << iN << " de "
             << cA << " hacia " << cC << endl;

        Hanoi(iN - 1, cB, cA, cC);
    }
}

int main() {
    int iN;

    cout << "TORRES DE HANOI" << endl;
    cout << "Ingrese el numero de discos: ";
    cin >> iN;

    Hanoi(iN, 'A', 'B', 'C');

    cout << "Total de movimientos: "
         << (1 << iN) - 1 << endl;

    return 0;
}
