#include <iostream>

using namespace std;

int main()
{
    int i = 1, iNTabla;
    char cRespuesta;
    
    cout << "Tablas de multiplicar "<<endl;
    cout << "De que numero desea la tabla de multiplicar "<<endl;
    cin >> iNTabla;
    do {
         cout << "Tabla del " << iNTabla << endl;
        
        for (int i = 1; i <= 10; i++) {
            cout << iNTabla << " x " << i << " = " << (iNTabla * i) << endl;
        }
        
        cout << "Desea imprimir el siguiente numero? (s/n): "<<endl;
        cin >> cRespuesta;
        
        	iNTabla += 1;
		
		} while (cRespuesta == 'S' || cRespuesta == 's');
		
		return 0;
		
}