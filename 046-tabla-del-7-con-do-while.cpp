#include <iostream>
using namespace std;

int main()
{
    int i = 1,iN= 10;
    
    cout << "TABLA DEL 7"<< endl;
    
    do{
        cout<<"7 x "<<i<< " = "<<i*7<<endl;
        i=i+1;
    }while(i<=iN);
	
    return 0;
}
