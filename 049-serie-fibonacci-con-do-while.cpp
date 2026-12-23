#include <iostream>
using namespace std;

int main() {
    int iN;
    long long iA = 0, iB = 1, iC;
    int i = 1;

    cout << "Ingrese la cantidad de terminos: ";
    cin >> iN;

    if (iN > 0) {
        do {
            if (i == 1) {
                cout << iA << " ";
            } else if (i == 2) {
                cout << iB << " ";
            } else {
                iC = iA + iB;
                iA = iB;
                iB = iC;
                cout << iC << " ";
            }
            i++;
        } while (i <= iN);
    } else {
        cout << "Por favor, ingrese un numero mayor a 0." << endl;
    }

    return 0;
}