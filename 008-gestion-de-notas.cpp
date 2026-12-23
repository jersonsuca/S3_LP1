#include <iostream>
using namespace std;

int main() {
    int iN, i, iAprobados=0, iDesaprobados=0;
    double aNotas[30], dSuma=0, dPromedio, dMayor, dMenor;

    cout.setf(ios::fixed);
    cout.precision(2);

    do {
    	cout << "GESTIONN DE NOTAS " << endl;
        cout << "\nIngrese la cantidad de estudiantes (1-30): "; cin >> iN;
        if(iN<1 || iN>30)
            cout << "Error: N debe estar entre 1 y 30.\n";
    } while(iN<1 || iN>30);

    cout<<"\n";

    for(i=0;i<iN;i++) {
        do {
            cout<<"Nota del estudiante "<<i+1<<": ";
            cin>>aNotas[i];
            if(aNotas[i]<0 || aNotas[i]>20)
                cout<<"Error: la nota debe estar entre 0 y 20.\n";
        } while(aNotas[i]<0 || aNotas[i]>20);
    }

    dMayor=aNotas[0];
    dMenor=aNotas[0];

    for(i=0;i<iN;i++) {
        dSuma+=aNotas[i];

        if(aNotas[i]>dMayor)
            dMayor=aNotas[i];

        if(aNotas[i]<dMenor)
            dMenor=aNotas[i];

        if(aNotas[i]>=10.5)
            iAprobados++;
        else
            iDesaprobados++;
    }

    dPromedio=dSuma/iN;

    cout<<"\n RESULTADOS \n";
    cout<<"Promedio general:\t"<<dPromedio<<"\n";
    cout<<"Nota mas alta:\t\t"<<dMayor<<"\n";
    cout<<"Nota mas baja:\t\t"<<dMenor<<"\n";
    cout<<"Aprobados:\t\t"<<iAprobados<<"\n";
    cout<<"Desaprobados:\t\t"<<iDesaprobados<<"\n";

    return 0;
}
