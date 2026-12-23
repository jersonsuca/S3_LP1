#include <iostream>
using namespace std;

int main()
{
    double dMonto, dSaldoTotal=0;
    char cRes;
    
    do{
    	cout << "ingrese el monto que desea ingresar (S/.1, S/.2, S/.5, S/.10, S/.20) : S/.";
    	cin >> dMonto;
    
    	if (dMonto != 1 && dMonto != 2 && dMonto != 5 && dMonto != 10 && dMonto != 20){
    	cout << "El valor ingresado no es correcto"<<endl;
    	break;
		}
        dSaldoTotal = dSaldoTotal + dMonto;
        cout << "Saldo actual : S/."<<dSaldoTotal<<endl;
        
        cout << "Desea ingresar mas dinero? (S = si, N = no): "<<endl;
        cin >> cRes;
    }while(cRes == 'S' || cRes == 's');
	
	cout<< "Saldo total = "<<dSaldoTotal<<endl; 
    return 0;
}
