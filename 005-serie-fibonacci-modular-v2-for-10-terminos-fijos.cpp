#include <iostream>
using namespace std;

int calcularF(int iN);

int main()
{
    cout << "SERIE FIBONACCI" << endl;
	calcularF(10);
    cout << "La serie Fibonacci de los primeros 10 numeros es: " << endl;
    
    return 0;
}

int calcularF(int iN)
{
    int iA = 0, iB = 1, iC;
    for (int i = 1; i <= iN; i++){
        cout << iA << " ";
        iC = iA + iB;
        iA = iB;
        iB = iC;
    }
    return 0;
}