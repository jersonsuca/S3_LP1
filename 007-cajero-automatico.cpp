#include <iostream>
#include <iomanip>

using namespace std;

void retiro(float & oSaldo) {
    float dMonto;
	cout << "CAJERO UTOMATICO" << endl;
    cout << "Ingrese el monto a retirar: S/ ";
    cin >> dMonto;
    
    if (dMonto <= 0) {
        cout << "Error: El monto debe ser mayor a 0.\n";
    } else if (dMonto > oSaldo) {
        cout << "Error: Fondos insuficientes. Saldo disponible: S/ " << oSaldo << "\n";
    } else {
        oSaldo -= dMonto;
        cout << "Retiro exitoso. Nuevo saldo: S/ " << oSaldo << "\n";
    }
}
int main() {
	float dSaldo = 2000.00f;
	int iOpcion;
    cout << fixed << setprecision(2);
	cout << "CAJERO AUTOMATICO" << endl;
    while (true) {
        cout << "\n[1] Consultar saldo\n[2] Retirar dinero\n[3] Salir\nElija una opcion: ";
        cin >> iOpcion;
        if (iOpcion == 1)
            cout << "Su saldo actual es: S/ " << dSaldo << "\n";
        else if (iOpcion == 2) 
            retiro(dSaldo);
        else if (iOpcion == 3) 
            cout << "Hasta luego!\n";
            break;
    }
    return 0;
}