#include <iostream>

using namespace std;

int main()
{
    int i = 1;
    char cRespuesta;

    do {
        cout << "Numero: " << i << endl;
        i=i+1;
        cout << "Desea imprimir el siguiente numero? (s/n): ";
        cin >> cRespuesta;
		} while (cRespuesta == 'S' || cRespuesta == 's');
		
		return 0;
		
}