// [CORREGIDO] sobraba un '-' al final de la declaracion (no compilaba)
#include <iostream>

using namespace std;

int main()
{
    int iN = 0, i;
    double dSuma = 0, dNota;
    
    cout << "Ingrese la cantidad de notas: "<<endl;
    cin >> iN;
    
    double aNotas[iN];
    
    for (i = 0; i < iN; i++) {
        cout << "Ingrese la nota " << i + 1 << ": "<<endl;
        cin >> dNota;
        aNotas[i] = dNota;
        dSuma = dSuma + dNota;
    }
    
    
    cout << "LA LISTA DE TODAS LAS NOTAS"<<endl;
    for (i = 0; i < iN; i++) {
        cout << "Nota en indice [" << i << "]: " << aNotas[i] << endl;
    }
    
    cout << "El promedio de notas es: " << dSuma / iN << endl;
    
    return 0;
}