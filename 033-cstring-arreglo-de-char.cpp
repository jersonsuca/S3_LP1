#include <iostream>

using namespace std;

int main()
{
    cout << "Hello world!" << endl;

    char aSaludo[5]={'H','o','l','a','\0'};
    char aSaludo2[]="Hola";
    cout << aSaludo << endl;
    cout << aSaludo2<< endl;
    cout << "Tamanio en memoria" << sizeof(aSaludo2) << endl;

    for(int i=0; aSaludo2[i]!='\0'; i++)
        cout << "Casilla " << i << " : " << aSaludo2[i]<<endl;

    return 0;
}