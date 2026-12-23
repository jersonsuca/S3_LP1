#include <iostream>
using namespace std;

int main() {
    double dSuma = 0,dAltoC=0;
    double dConsumo=0;

    cout << "CONSUMO DE kWh UN HOGAR DURANTE 7 DIAS" << endl;

    for (int i = 1; i <= 7; i++) {
    	cout << "Ingrese el consumo en kWh dia " << i << ": "<<endl;
    	cin >> dConsumo;
        dSuma = dSuma + dConsumo;
        
        if (dConsumo > 15) {
            dAltoC += 1;
        }
    }
    
    double dProm = dSuma / 7
	;

    cout << "Consumo acumulado total de la semana: " << dSuma << endl;
	cout << "El promedio diario: " << dProm << endl;
	cout << "Cantidad de dias con exceso de consumo: " << dAltoC << endl;

    return 0;
}