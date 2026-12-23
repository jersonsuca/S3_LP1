#include <iostream>
#include <iomanip>
using namespace std;

// ORDENAMIENTO BURBUJA CON BANDERA
void burbuja(string aP[], int aPrecio[], int aU[],
             int aIng[], int iN, int &oComp,
             int &oInter, int &oPasadas) {

    oComp=0;
    oInter=0;
    oPasadas=0;
    bool bBandera=true;

    while(bBandera && oPasadas<iN-1) {
        bBandera=false;
        oPasadas++;

        for(int j=0; j<iN-oPasadas; j++) {
            oComp++;

            if(aIng[j]<aIng[j+1] ||
              (aIng[j]==aIng[j+1] && aU[j]<aU[j+1])) {

                int iAux=aIng[j];
                aIng[j]=aIng[j+1];
                aIng[j+1]=iAux;

                iAux=aPrecio[j];
                aPrecio[j]=aPrecio[j+1];
                aPrecio[j+1]=iAux;

                iAux=aU[j];
                aU[j]=aU[j+1];
                aU[j+1]=iAux;

                string sTemp=aP[j];
                aP[j]=aP[j+1];
                aP[j+1]=sTemp;

                oInter++;
                bBandera=true;
            }
        }
    }
}

// MOSTRAR TABLA
void mostrar(string aP[], int aPrecio[], int aU[],
             int aIng[], int iN) {

    cout << "\n";
    cout << left << setw(22) << "PLATO"
         << setw(12) << "PRECIO"
         << setw(12) << "UNIDADES"
         << "INGRESO\n";

    cout << "--------------------------------------------------\n";

    for(int i=0; i<iN; i++) {
        cout << left << setw(22) << aP[i]
             << setw(12) << aPrecio[i]
             << setw(12) << aU[i]
             << aIng[i] << endl;
    }
}

// PROCESAR ESCENARIOS
void escenario(string sNombre, string aP[],
               int aPrecio[], int aU[], int aIng[], int iN) {

    int iC, iIn, iPa;

    cout << "\n========================================";
    cout << "\n" << sNombre;
    cout << "\n========================================";

    burbuja(aP,aPrecio,aU,aIng,iN,iC,iIn,iPa);

    mostrar(aP,aPrecio,aU,aIng,iN);

    cout << "\nComparaciones: " << iC;
    cout << "\nIntercambios: " << iIn;
    cout << "\nPasadas: " << iPa << endl;
}

int main() {
    const int kN=8;

    string aPlatos[8]={
        "Aji de gallina","Chairo","Trucha frita",
        "Lomo saltado","Sopa de quinua",
        "Pollo broaster","Cuy chactado",
        "Tallarin saltado"
    };

    int aPrecio[8]={8,5,12,10,4,9,25,7};
    int aUnidades[8]={45,60,25,50,70,40,8,30};
    int aIngreso[8];

    int iTotal=0, iTotalU=0, iMayores=0;
    int iMayor=0, iPos=0;

    cout << "\n========================================";
    cout << "\n       MENU DEL COMEDOR UNIVERSITARIO";
    cout << "\n========================================";

    // CALCULAR INGRESOS
    for(int i=0; i<kN; i++) {
        aIngreso[i]=aPrecio[i]*aUnidades[i];
        iTotal+=aIngreso[i];
        iTotalU+=aUnidades[i];

        if(aUnidades[i]>aUnidades[iMayor])
            iMayor=i;
    }

    cout << "\n\nVENTAS DE LA SEMANA";
    mostrar(aPlatos,aPrecio,aUnidades,aIngreso,kN);

    // ESTADISTICAS
    float dPromedio=(float)iTotal/kN;

    for(int i=0; i<kN; i++)
        if(aIngreso[i]>dPromedio)
            iMayores++;

    cout << "\n========================================";
    cout << "\n             ESTADISTICAS";
    cout << "\n========================================";

    cout << "\nIngreso total: S/ " << iTotal;
    cout << "\nPromedio: S/ " << fixed << setprecision(2) << dPromedio;
    cout << "\nPlatos sobre el promedio: " << iMayores;
    cout << "\nUnidades totales: " << iTotalU;
    cout << "\nPlato mas vendido: " << aPlatos[iMayor];
    cout << "\nUnidades vendidas: " << aUnidades[iMayor];

    // BUSQUEDA SECUENCIAL
    cout << "\n\n========================================";
    cout << "\n          BUSQUEDA SECUENCIAL";
    cout << "\n========================================";

    string sBuscar="Trucha frita";
    int iEncontrado=-1;

    for(int i=0; i<kN; i++) {
        if(aPlatos[i]==sBuscar) {
            iEncontrado=i;
            break;
        }
    }

    cout << "\nBuscar: " << sBuscar;

    if(iEncontrado!=-1)
        cout << "\nEncontrado en orden original: " << iEncontrado+1;
    else
        cout << "\nNo encontrado";

    sBuscar="Arroz chaufa";
    iEncontrado=-1;

    for(int i=0; i<kN; i++)
        if(aPlatos[i]==sBuscar) {
            iEncontrado=i;
            break;
        }

    cout << "\nBuscar: " << sBuscar;

    if(iEncontrado==-1)
        cout << "\nNo encontrado";

    // COPIAS PARA ORDENAR
    string aP[8];
    int aPr[8], aU[8], aIng[8];

    for(int i=0; i<kN; i++) {
        aP[i]=aPlatos[i];
        aPr[i]=aPrecio[i];
        aU[i]=aUnidades[i];
        aIng[i]=aPrecio[i]*aUnidades[i];
    }

    int iC,iIn,iPa;

    burbuja(aP,aPr,aU,aIng,kN,iC,iIn,iPa);

    cout << "\n\n========================================";
    cout << "\n          RANKING DE INGRESOS";
    cout << "\n========================================";

    mostrar(aP,aPr,aU,aIng,kN);

    cout << "\nComparaciones: " << iC;
    cout << "\nIntercambios: " << iIn;
    cout << "\nPasadas: " << iPa;

    // PRIMER INGRESO MENOR A 250
    cout << "\n\nPRIMER PLATO CON INGRESO MENOR A S/ 250";

    for(int i=0; i<kN; i++) {
        if(aIng[i]<250) {
            cout << "\nPlato: " << aP[i];
            cout << "\nPuesto: " << i+1;
            cout << "\nIngreso: S/ " << aIng[i];
            break;
        }
    }

    // MEJOR CASO
    string aPm[8];
    int aPrm[8], aUm[8], aIm[8];

    for(int i=0; i<kN; i++) {
        aPm[i]=aP[i];
        aPrm[i]=aPr[i];
        aUm[i]=aU[i];
        aIm[i]=aIng[i];
    }

    escenario("MEJOR CASO: YA ORDENADO",
              aPm,aPrm,aUm,aIm,kN);

    // PEOR CASO: INVERTIDO
    string aPi[8];
    int aPri[8], aUi[8], aIi[8];

    for(int i=0; i<kN; i++) {
        int j=kN-1-i;
        aPi[i]=aP[j];
        aPri[i]=aPr[j];
        aUi[i]=aU[j];
        aIi[i]=aIng[j];
    }

    escenario("PEOR CASO: INVERTIDO",
              aPi,aPri,aUi,aIi,kN);

    cout << "\n========================================";
    cout << "\n             FIN DEL PROGRAMA";
    cout << "\n========================================\n";

    return 0;
}