#include<iostream>
using namespace std;

int fibo(int iN) {
    if (iN <= 1) return iN;
    return fibo(iN - 1) + fibo(iN - 2);
}

void imp(int iN, int i = 0) {
    if (i > iN) return;
    cout << fibo(i) << " ";
    imp(iN, i + 1);
}
 
int main() {
    int iNumero = 10;
    imp(iNumero);
    return 0;
}