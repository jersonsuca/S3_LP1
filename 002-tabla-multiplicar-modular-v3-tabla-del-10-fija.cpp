#include <iostream>
using namespace std;

int calcularTabla(int iN);

int main()
{
    cout << "TABLA DE MULTIPLICAR DEL 10" << endl;
    calcularTabla(10);
    return 0;
}

int calcularTabla(int iN)
{
    for (int i = 1; i <= 10; i++)
    {
        cout << iN << " x " << i << " = " << iN * i << endl;
    }
    return 0;
}