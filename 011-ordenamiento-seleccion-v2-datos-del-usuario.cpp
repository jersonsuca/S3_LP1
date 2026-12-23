#include <iostream>
#include <vector>
#include <algorithm> 

using namespace std;

void selectionSort(vector<int>& aArr) {
    int iN = aArr.size();
    
    for (int i = 0; i < iN - 1; i++) {
        
        int iMinIndex = i;
        for (int j = i + 1; j < iN; j++) {
            if (aArr[j] < aArr[iMinIndex]) {
                iMinIndex = j;
            }
        }
        
        
        if (iMinIndex != i) {
            swap(aArr[i], aArr[iMinIndex]);
        }
    }
}

int main() {
    int iCantidad;
    
    cout << "Cuantos numeros deseas ingresar?: ";
    cin >> iCantidad;
   
    vector<int> aNumeros(iCantidad);
    
    cout << "Ingresa los " << iCantidad << " numeros :" << endl;
    for (int i = 0; i < iCantidad; i++) {
        cout << "Numero [" << i + 1 << "]: ";
        cin >> aNumeros[i];
    }
    
    cout << "\nVector original: [ ";
    for (int iNum : aNumeros) {
        cout << iNum << " ";
    }
    cout << "]" << endl;
    
    selectionSort(aNumeros);
    
    cout << "Vector ordenado: [ ";
    for (int iNum : aNumeros) {
        cout << iNum << " ";
    }
    cout << "]" << endl;
    
    return 0;
}