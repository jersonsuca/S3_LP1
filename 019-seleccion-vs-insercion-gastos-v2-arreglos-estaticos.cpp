#include <iostream>
#include <iomanip>
#include <string>
using namespace std;

const int kN = 7;
string aDias[kN] = {"Lunes", "Martes", "Miercoles", "Jueves", "Viernes", "Sabado", "Domingo"};

void mostrar(string sTitulo, int aA[]){
	cout << sTitulo;
	for(int i = 0; i < kN; i++){
		cout << aA[i] << " ";
	}
	cout << endl;
}

void copiar(int aOrigen[], int aDestino[]){
	for(int i = 0; i < kN; i++){
		aDestino[i] = aOrigen[i];
	}
}

// Seleccion: mayor a menor
void seleccion(int aA[], int &oComp, int &oInterc){
	oComp = 0;
	oInterc = 0;
	for(int i = 0; i < kN - 1; i++){
		int iPos = i;
		for(int j = i + 1; j < kN; j++){
			oComp++;
			if(aA[j] > aA[iPos]){
				iPos = j;
			}
		}
		if(iPos != i){
			int iAux = aA[i];
			aA[i] = aA[iPos];
			aA[iPos] = iAux;
			oInterc++;
		}
	}
}

// Insercion: mayor a menor (desplazamientos = movimientos)
void insercion(int aA[], int &oComp, int &oMov){
	oComp = 0;
	oMov = 0;
	for(int i = 1; i < kN; i++){
		int iClave = aA[i];
		int j = i - 1;
		while(j >= 0){
			oComp++;
			if(aA[j] < iClave){
				aA[j + 1] = aA[j];
				oMov++;
				j--;
			}
			else{
				break;
			}
		}
		aA[j + 1] = iClave;
	}
}

// Busqueda secuencial del gasto maximo en la lista original
int buscarMayor(int aA[], int &oComp){
	oComp = 0;
	int iMaximo = aA[0];
	int iPos = 0;
	for(int i = 1; i < kN; i++){
		oComp++;
		if(aA[i] > iMaximo){
			iMaximo = aA[i];
			iPos = i;
		}
	}
	return iPos;
}

void probar(string sNombre, int aBase[]){
	int aA[kN], aB[kN];
	int iCs, iIs, iCi, iMi;
	copiar(aBase, aA);
	copiar(aBase, aB);
	seleccion(aA, iCs, iIs);
	insercion(aB, iCi, iMi);
	cout << "\n--- " << sNombre << " ---" << endl;
	mostrar("Entrada:    ", aBase);
	mostrar("Seleccion:  ", aA);
	cout << "  Comparaciones: " << iCs << " | Intercambios: " << iIs << endl;
	mostrar("Insercion:  ", aB);
	cout << "  Comparaciones: " << iCi << " | Desplazamientos: " << iMi << endl;
}

int main(){
	int aGastos[kN] = {12, 5, 20, 8, 15, 3, 10};
	int aOrden[kN];

	// 1. Ordenar con seleccion
	copiar(aGastos, aOrden);
	int iCompS, iIntS;
	seleccion(aOrden, iCompS, iIntS);
	cout << "=== 1. ORDENAMIENTO POR SELECCION (mayor a menor) ===" << endl;
	mostrar("Original: ", aGastos);
	mostrar("Ordenado: ", aOrden);

	// 2. Total, promedio, dias sobre el promedio
	int iTotal = 0;
	for(int i = 0; i < kN; i++){
		iTotal += aGastos[i];
	}
	double dPromedio = (double)iTotal / kN;
	int iSobre = 0;
	for(int i = 0; i < kN; i++){
		if(aGastos[i] > dPromedio){
			iSobre++;
		}
	}
	cout << "\n=== 2. ESTADISTICAS ===" << endl;
	cout << "Total: S/ " << iTotal << endl;
	cout << fixed << setprecision(2);
	cout << "Promedio: S/ " << dPromedio << endl;
	cout << "Dias por encima del promedio: " << iSobre << endl;

	// 3. Busqueda secuencial
	int iCompB;
	int iPos = buscarMayor(aGastos, iCompB);
	cout << "\n=== 3. BUSQUEDA SECUENCIAL ===" << endl;
	cout << "Gasto mas alto: S/ " << aGastos[iPos] << " el dia " << aDias[iPos] << " (" << iCompB << " comparaciones)" << endl;

	// 4. Seleccion vs insercion
	int aB[kN], iCompI, iMovI;
	copiar(aGastos, aB);
	insercion(aB, iCompI, iMovI);
	cout << "\n=== 4. SELECCION vs INSERCION (lista original) ===" << endl;
	cout << "Seleccion -> Comparaciones: " << iCompS << " | Intercambios: " << iIntS << endl;
	cout << "Insercion -> Comparaciones: " << iCompI << " | Desplazamientos: " << iMovI << endl;

	// 5. Escenarios extra
	int aYaOrdenado[kN] = {20, 15, 12, 10, 8, 5, 3};
	int aInvertido[kN] = {3, 5, 8, 10, 12, 15, 20};
	cout << "\n=== 5. ESCENARIOS EXTRA ===";
	probar("Ya ordenado (mayor a menor)", aYaOrdenado);
	probar("Invertido (menor a mayor)", aInvertido);

	return 0;
}