#include <iostream>

using namespace std;

int main()
{
    cout<<"Hello World"<<endl;
    string sTexto;
    cout<<"Escriba una frase: "<<endl;
    getline(cin,sTexto);
    int iVocales=0, iConosonantes=0, iDigitos=0, iEspaios=0;
    for(char cC : sTexto){
        char cM=tolower(cC);
        if(isalpha(cC)){
            if( cM=='a' || cM=='e' || cM=='i' || cM=='o' || cM=='u')
                iVocales++;
            else
                iConosonantes++;
        }
    }
    cout<<"Vocales "<<iVocales<<endl;
    cout<<"Conosonantes "<<iConosonantes<<endl;

    return 0;
}