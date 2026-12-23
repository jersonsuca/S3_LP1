// [CORREGIDO] faltaba el limite del for 'i <= ;' (programa incompleto)
#include <iostream>
using namespace std;

int tabla(int iN);

int main() {
    int iN;
    cout << "Ingrese el numero del cual desea ver la tabla: " << endl;
    cin >> iN;

    int iTotal = tabla(iN);

    return 0;
}

int tabla(int iN) {
    int i;
    for (int i = 1; i <= 10; i++) { 
        cout << iN << " * " << i << " = " << iN * i << endl;
    }
    return 1;
}