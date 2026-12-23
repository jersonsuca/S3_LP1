#include<iostream>
using namespace std;

int factorial(int iN){    
	if (iN == 0)
		return 1;
	else
		return factorial(iN-1)*iN;
}

int main ()
{
	int iN;
	
	cout << "Ingrese un numero entero y positivo n: " << endl;   
	cin >> iN;
	
	cout << "El factorial de " << iN << " es : " << factorial(iN) << endl;  
	return 0;                  
}
