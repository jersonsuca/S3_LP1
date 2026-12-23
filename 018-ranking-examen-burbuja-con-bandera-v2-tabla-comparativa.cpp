//Problema: "El ranking del primer examen"
#include <iostream>
#include <string>
using namespace std;

const int kN=8;
const int kNotaAprobatoria=11;

void bubbleSort(int aV[], int iN, long &oComparaciones, long &oIntercambios, int &oPasadas) {
    int i=0;
    bool bHuboCambio;

    oComparaciones=0;
    oIntercambios=0;
    oPasadas=0;

    do {
        bHuboCambio=false;
        oPasadas++;

        for(int j=0;j<iN-1-i;j++) {
            oComparaciones++;

            if(aV[j]<aV[j+1]) {
                int iAux=aV[j];
                aV[j]=aV[j+1];
                aV[j+1]=iAux;

                oIntercambios++;
                bHuboCambio=true;
            }
        }

        i++;
    } while(bHuboCambio && i<iN-1);
}

void mostrarNotas(int aV[], int iN) {
    for(int i=0;i<iN;i++)
        cout<<aV[i]<<" ";

    cout<<"\n";
}

void mostrarRanking(int aV[], int iN) {
    cout<<"Puesto\tNota\tEstado\n";
    cout<<"------\t----\t------\n";

    for(int i=0;i<iN;i++) {
        cout<<i+1<<"\t"<<aV[i]<<"\t";

        if(aV[i]>=kNotaAprobatoria)
            cout<<"Aprobado";
        else
            cout<<"Desaprobado";

        cout<<"\n";
    }
}

void analizar(string sTitulo, int aOriginal[], int iN, long &oComparaciones, long &oIntercambios, int &oPasadas) {
    int aV[kN];
    int iAprobados=0;
    double dSuma=0;

    for(int i=0;i<iN;i++)
        aV[i]=aOriginal[i];

    cout<<sTitulo<<"\n";

    cout<<"Notas antes de ordenar: ";
    mostrarNotas(aV,iN);
    cout<<"\n";

    bubbleSort(aV,iN,oComparaciones,oIntercambios,oPasadas);

    cout<<"RANKING (mayor a menor)\n";
    mostrarRanking(aV,iN);
    cout<<"\n";

    for(int i=0;i<iN;i++) {
        dSuma=dSuma+aV[i];

        if(aV[i]>=kNotaAprobatoria)
            iAprobados++;
    }

    cout<<"Promedio del grupo: "<<dSuma/iN<<"\n";
    cout<<"Aprobaron: "<<iAprobados<<" de "<<iN<<"\n";
    cout<<"Desaprobaron: "<<iN-iAprobados<<"\n";
    cout<<"\n";

    cout<<"Comparaciones\tIntercambios\tPasadas\n";
    cout<<oComparaciones<<"\t\t"<<oIntercambios<<"\t\t"<<oPasadas<<"\n";
    cout<<"\n";
}

int main() {
    int aNotas[kN]={12,17,9,15,20,11,14,8};
    int aMejor[kN]={20,17,15,14,12,11,9,8};
    int aPeor[kN]={8,9,11,12,14,15,17,20};

    long aComp[3];
    long aInter[3];
    int aPas[3];

    analizar("ESCENARIO 1: Notas reales del grupo",aNotas,kN,aComp[0],aInter[0],aPas[0]);
    analizar("ESCENARIO 2: Mejor caso (ya ordenadas)",aMejor,kN,aComp[1],aInter[1],aPas[1]);
    analizar("ESCENARIO 3: Peor caso (al reves)",aPeor,kN,aComp[2],aInter[2],aPas[2]);

    cout<<"TABLA COMPARATIVA\n";
    cout<<"Caso\tComp.\tInterc.\tPasadas\n";
    cout<<"Real\t"<<aComp[0]<<"\t"<<aInter[0]<<"\t"<<aPas[0]<<"\n";
    cout<<"Mejor\t"<<aComp[1]<<"\t"<<aInter[1]<<"\t"<<aPas[1]<<"\n";
    cout<<"Peor\t"<<aComp[2]<<"\t"<<aInter[2]<<"\t"<<aPas[2]<<"\n";

    return 0;
}