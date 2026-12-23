#include<iostream>
using namespace std;

int factorial(int iN){
	if (iN == 0)
		return 1;
	else
		return factorial(iN-1) * iN;
}

int suma(int iN){
	if (iN == 0)                     
		return 0;
	else
		return factorial(iN) + suma(iN-1);   
}

int main ()
{
	int iN;
	
	cout << "Ingrese un numero n: " << endl;
	cin >> iN;
	
	cout << "La suma de 1! + ... + " << iN << "! es : " << suma(iN) << endl;
	
	return 0;
}