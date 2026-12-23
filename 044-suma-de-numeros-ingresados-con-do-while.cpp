#include <iostream>
using namespace std;

int main()
{
    int iSuma = 0,iN= 0;
    
    do{
        cout<<"Numero :"<<iN<<endl;
        cin >> iN;
        iSuma = iSuma + iN;
        iN = iN + 1;
    } while(iN <= 10);

    return 0;
}

//suma parcial