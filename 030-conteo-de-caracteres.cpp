#include <iostream>

using namespace std;

int main()
{
    cout << "Hello world!" << endl;
    string sTexto;
    cout << "Escriba una frase:";
    getline(cin,sTexto);
    int iVocales=0, iConsonantes=0,iDigitos=0, iEspacios=0;
    for(char cC : sTexto){
        char cM = tolower(cC);
        if(isalpha(cC)){
            if(cM == 'a' || cM == 'e' || cM == 'i' || cM == 'o' || cM == 'u')
                iVocales++;
            else
                iConsonantes++;
        }else if (isdigit(cC)){
        	iDigitos++;
		}else if (isspace(cC)){
			iEspacios++;
		}
    }
    cout << "Vocales: " << iVocales << endl;
    cout << "Consonantes: " << iConsonantes << endl;
    cout << "Digitos: " << iDigitos << endl;
    cout << "espacios: " << iEspacios << endl;
    return 0;
}