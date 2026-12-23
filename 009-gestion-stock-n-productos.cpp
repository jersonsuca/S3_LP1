#include <iostream>
using namespace std;

int main() {
    int iN, i, iLimite, iTotal=0, iBajoLimite=0;
    int aStock[20], iMayor, iMenor, iPosMayor=0, iPosMenor=0;

    do {
    	cout << "GESTION DEL STOCK DE UN CONJUNTO DE N PRODUCTOS (N ingresado por el usuario, entre 1 y 20)" << endl;
        cout<<"Ingrese la cantidad de productos (1-20): ";
        cin>>iN;
        if(iN<1 || iN>20)
            cout<<"Error: N debe estar entre 1 y 20.\n";
    } while(iN<1 || iN>20);

    cout<<"\n";

    for(i=0;i<iN;i++) {
        do {
            cout<<"Unidades del producto "<<i+1<<": ";
            cin>>aStock[i];
            if(aStock[i]<0)
                cout<<"Error: las unidades no pueden ser negativas.\n";
        } while(aStock[i]<0);
    }

    do {
        cout<<"\nIngrese el limite minimo de stock (L): "; cin >> iLimite;
        if(iLimite<0)
            cout<<"Error: el limite no puede ser negativo.\n";
    } while(iLimite<0);

    iMayor=aStock[0];
    iMenor=aStock[0];

    for(i=0;i<iN;i++) {
        iTotal+=aStock[i];

        if(aStock[i]>iMayor) {
            iMayor=aStock[i];
            iPosMayor=i;
        }

        if(aStock[i]<iMenor) {
            iMenor=aStock[i];
            iPosMenor=i;
        }

        if(aStock[i]<iLimite)
            iBajoLimite++;
    }

    cout<<"\n--- REPORTE DE INVENTARIO ---\n";
    cout<<"Total en existencia:\t"<<iTotal<<" unidades\n";
    cout<<"Mayor stock:\t\tProducto "<<iPosMayor+1<<" (indice "<<iPosMayor+1<<") con "<<iMayor<<" unidades\n";
    cout<<"Menor stock:\t\tProducto "<<iPosMenor+1<<" (indice "<<iPosMenor+1<<") con "<<iMenor<<" unidades\n";
    cout<<"Productos bajo L="<<iLimite<<":\t"<<iBajoLimite<<"\n";

    if(iBajoLimite>0)
        cout<<"\nALERTA: hay "<<iBajoLimite<<" producto(s) que requieren reabastecimiento.\n";
    else
        cout<<"\nTodos los productos cumplen con el stock minimo.\n";

    return 0;
}
