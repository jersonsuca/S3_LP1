#include <iostream>
using namespace std;

int main()
{
    int i = 1, iSuma = 0,iN= 0, iNum;
    
    cout << "ingrese la cantidad de datos : ";
    cin >> iN;
    
    do{
        cout<<"Ingrese numero :"<<i<<endl;
        cin >> iNum;
        iSuma = iSuma + iNum;
        i=i+1;
    }while(i<=iN);
	
	cout<< "Suma total = "<<iSuma<<endl; 
	cout<<"Promedio = "<<iSuma/iN<<endl;
    return 0;
}

