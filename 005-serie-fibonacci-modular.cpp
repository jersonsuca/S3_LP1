#include <iostream>
using namespace std;
void Fibonacci(int iN);

int main() {
    int iN;

    cout << "Ingrese la cantidad de terminos: ";
    cin >> iN;

    if (iN > 0) {
        Fibonacci(iN);
    } else {
        cout << "Por favor, ingrese un numero mayor a 0." << endl;
    }

    return 0;
}

void Fibonacci(int iN) {
    int iA = 0, iB = 1, iC;
    int i = 1;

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

    cout << endl;
}