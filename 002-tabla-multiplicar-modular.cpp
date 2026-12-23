#include <iostream>
using namespace std;

//variable global 
int iN; 

//prototipo de la funcion 
void mostrarTabla(int);

int main(){
    cout << "Ingrese un numero (1 al 9) ";
    cin >> iN; 
    cout << "\nTabla de multiplicar del : " << iN << "\n";
    mostrarTabla(iN);
    return 0;
}

//funcion que muestra la tabla de multiplicar 
void mostrarTabla(int iN){
    int i; // Variable Local 
    for (i = 1; i <= 10; i++)   
    {
        cout << iN << " * " << i << " = " << iN*i << endl;
    }
}