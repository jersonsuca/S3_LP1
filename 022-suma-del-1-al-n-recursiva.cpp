// [CORREGIDO] faltaba la llave final '}' del main (programa incompleto)
#include<iostream>
using namespace std;

int suma(int iN){
	if (iN == 0)                
		return 0;
	else
		return suma(iN-1) + iN;  
}

int main ()
{
	int iN;
	
	cout << "Ingrese un numero n: " << endl;
	cin >> iN;
	
	cout << "La suma de 1 a " << iN << " es : " << suma(iN) << endl;
	return 0;
}
