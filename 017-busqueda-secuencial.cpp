#include <iostream>
#include <vector>

using namespace std;

int main (){
	int iN, i, iValor, iIndice = -1, iIteracion = 0;
	int aArreglo[100];
	
	cout << "Ingrese la cantidad de elementos del arreglo: ";
	cin >> iN; 
	
	cout << "Ingreso de valores: " << endl; 
	
    for (i = 0; i < iN; i++) {
        cout << "Elemento [" << i << "]: ";
        cin >> aArreglo[i];
        }
	
	cout << "Arreglo : " << endl;
	cout <<  "[ "; 
	
    for (i = 0; i < iN; i++) {
        cout << aArreglo[i] << " ";
    }
    
	cout << "]" << endl;
	
	cout << "Que valor desea buscar? ";
    cin >> iValor;
    

    for (i = 0; i < iN; i++) {
        iIteracion++;                
        if (aArreglo[i] == iValor) {
            iIndice = i;
            break;              
        }
    }
	
    if (iIndice != -1) {
        cout << "Valor buscado: " << iValor << endl;
        cout << "Indice: " << iIndice << endl;
        cout << "Iteracion: " << iIteracion << endl;
        cout << "Contenido:  arreglo[" << iIndice << "] = " << aArreglo[iIndice] << endl;
    } else {
        cout << "El valor " << iValor << " NO se encontro en el arreglo"<<endl;
    }

    return 0;
	
}