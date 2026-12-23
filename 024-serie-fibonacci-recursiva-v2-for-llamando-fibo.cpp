#include <iostream>

using namespace std;
	int fibo(int iN) {
    	if (iN == 0)
    		return 0;
		else if (iN <= 1) 
        	return iN;
        else
    		return fibo(iN - 1) + fibo(iN - 2);
}
int main() {
    int iN;

    cout << "Ingresa un numero: ";
    cin >> iN;
    for (int i = 0; i <= iN; i++) {
        cout << fibo(i);
        if (i < iN) 
            cout << ", ";
    }

}