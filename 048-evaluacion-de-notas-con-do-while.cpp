// [CORREGIDO] linea 'nota <=5 10.4' invalida y cadena if/else mal encadenada (no compilaba)
#include <iostream>
using namespace std;

int main()
{
    double dNota,dN,i=0;
    
    cout<<"Ingrese la cantidad de notas"<<endl;
    cin >> dN;
    
    do {
        cout << "Ingrese la nota del Examen Parcial (0 a 20) "<<i<<" : "<<endl;
        cin >> dNota;

        if (dNota < 0 || dNota > 20) {
            cout <<endl<< "La nota ingresada no es correcta " << endl;
        }
        else if (dNota >= 10.5 && dNota <= 20) {
        cout << "Estado: Aprobado" << endl;
    	} 
    	else if (dNota >= 0 && dNota <= 10.4) {
        cout << "Estado: Desprobado" << endl;
    	}
		else {
        cout << "nota no valida" << endl;
   		}
   		 i = i + 1;
    } while (i<=dN);


    return 0;
}
