#include <iostream>
using namespace std;
int main()
{
cout<< "hello word" <<endl;
string sCorreo="katerinebaldarrago@unap.edu.pe";
cout<<"longitud: "<<sCorreo.length()<<endl;
cout<<"primer caracter "<<sCorreo[0]<<endl;
cout<<"ultimo caracter "<<sCorreo[sCorreo.length()-1]<<endl;
size_t iPos=sCorreo.find('@');
if(iPos!=string::npos) {
	string sUsuario=sCorreo.substr(0,iPos);
	string sDominio=sCorreo.substr(iPos+1);
	cout<<"usuario: "<<sUsuario<<endl;
	cout<<"dominio: "<<sDominio<<endl;
}
string sSaludo="hello";
sSaludo= sSaludo+','+"mundo";
sSaludo +="!";
cout<<sSaludo<<endl;
	return 0;
}