#include <iostream>
using namespace std;

int main()
{
    cout << "Hello world!" << endl;
    int i=1, iSuma = 0 ;
    do{
        cout<<"Numero :"<<i<<endl;
        iSuma = i + 1;
        i=i+1;
    }while(i<=10);
    
    cout << "La suma total es : " << iSuma ;

    return 0;
}