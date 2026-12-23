#include <iostream>
#include <iomanip>
#include <string>
using namespace std;

const int kN = 8;

struct Plato{
	string sNombre;
	double dPrecio;
	int iUnidades;
	double dIngreso;
};

// Datos del enunciado (en el orden de la pizarra)
Plato aDatos[kN] = {
	{"Aji de gallina", 8, 45, 0},
	{"Chairo", 5, 60, 0},
	{"Trucha frita", 12, 25, 0},
	{"Lomo saltado", 10, 50, 0},
	{"Sopa de quinua", 4, 70, 0},
	{"Pollo broaster", 9, 40, 0},
	{"Cuy chactado", 25, 8, 0},
	{"Tallarin saltado", 7, 30, 0}
};

const double kLimite = 250;

void copiar(Plato aOrigen[], Plato aDestino[]){
	for(int i = 0; i < kN; i++){
		aDestino[i] = aOrigen[i];
	}
}

void mostrar(string sTitulo, Plato aA[]){
	cout << sTitulo << endl;
	for(int i = 0; i < kN; i++){
		cout << "  " << (i + 1) << ". " << left << setw(18) << aA[i].sNombre << right
			<< "S/ " << setw(6) << aA[i].dIngreso << "  (" << aA[i].iUnidades << " und)" << endl;
	}
}

// Criterios: 1) mayor ingreso, 2) si empatan, mayor cantidad de unidades
bool debeIntercambiar(Plato oX, Plato oY){
	if(oX.dIngreso < oY.dIngreso){
		return true;
	}
	if(oX.dIngreso == oY.dIngreso && oX.iUnidades < oY.iUnidades){
		return true;
	}
	return false;
}

// Burbuja con bandera
void burbuja(Plato aA[], int &oComp, int &oInterc, int &oPasadas){
	oComp = 0;
	oInterc = 0;
	oPasadas = 0;
	bool bHuboCambio = true;
	for(int i = 0; i < kN - 1 && bHuboCambio; i++){
		bHuboCambio = false;
		oPasadas++;
		for(int j = 0; j < kN - 1 - i; j++){
			oComp++;
			if(debeIntercambiar(aA[j], aA[j + 1])){
				Plato oAux = aA[j];
				aA[j] = aA[j + 1];
				aA[j + 1] = oAux;
				oInterc++;
				bHuboCambio = true;
			}
		}
	}
}

// Busqueda secuencial por nombre: devuelve puesto (1..N) o -1
int buscarPorNombre(Plato aA[], string sNombre, int &oComp){
	oComp = 0;
	for(int i = 0; i < kN; i++){
		oComp++;
		if(aA[i].sNombre == sNombre){
			return i + 1;
		}
	}
	return -1;
}

// Primer plato del ranking con ingreso menor al limite
int buscarMenorLimite(Plato aA[], int &oComp){
	oComp = 0;
	for(int i = 0; i < kN; i++){
		oComp++;
		if(aA[i].dIngreso < kLimite){
			return i + 1;
		}
	}
	return -1;
}

void probar(string sNombre, Plato aBase[]){
	Plato aA[kN];
	int iC, iS, iP;
	copiar(aBase, aA);
	burbuja(aA, iC, iS, iP);
	cout << "\n--- " << sNombre << " ---" << endl;
	cout << "Comparaciones: " << iC << " | Intercambios: " << iS << " | Pasadas: " << iP << endl;
}

int main(){
	// 1. Ingreso de cada plato
	for(int i = 0; i < kN; i++){
		aDatos[i].dIngreso = aDatos[i].dPrecio * aDatos[i].iUnidades;
	}
	cout << fixed << setprecision(2);
	cout << "=== 1. INGRESO DE CADA PLATO ===" << endl;
	for(int i = 0; i < kN; i++){
		cout << left << setw(18) << aDatos[i].sNombre << right << "S/ " << aDatos[i].dPrecio
			<< " x " << aDatos[i].iUnidades << " = S/ " << aDatos[i].dIngreso << endl;
	}

	// 2. Ranking con burbuja con bandera
	Plato aRanking[kN];
	int iComp, iInterc, iPasadas;
	copiar(aDatos, aRanking);
	burbuja(aRanking, iComp, iInterc, iPasadas);
	cout << "\n=== 2. RANKING (burbuja con bandera) ===" << endl;
	mostrar("Ranking:", aRanking);

	// 3. Totales, promedio, platos sobre el promedio, plato mas vendido
	double dTotal = 0;
	int iUnidadesTotales = 0;
	for(int i = 0; i < kN; i++){
		dTotal += aDatos[i].dIngreso;
		iUnidadesTotales += aDatos[i].iUnidades;
	}
	double dPromedio = dTotal / kN;
	int iSobre = 0;
	int iMasVendido = 0;
	for(int i = 0; i < kN; i++){
		if(aDatos[i].dIngreso > dPromedio){
			iSobre++;
		}
		if(aDatos[i].iUnidades > aDatos[iMasVendido].iUnidades){
			iMasVendido = i;
		}
	}
	cout << "\n=== 3. ESTADISTICAS ===" << endl;
	cout << "Ingreso total: S/ " << dTotal << endl;
	cout << "Ingreso promedio: S/ " << dPromedio << endl;
	cout << "Platos que superan el promedio: " << iSobre << endl;
	cout << "Unidades totales: " << iUnidadesTotales << endl;
	cout << "Plato mas vendido: " << aDatos[iMasVendido].sNombre << " (" << aDatos[iMasVendido].iUnidades << " und)" << endl;

	// 4. Busquedas secuenciales sobre el ranking
	int iCb;
	cout << "\n=== 4. BUSQUEDA SECUENCIAL ===" << endl;
	string sBuscado1 = "Lomo saltado";
	string sBuscado2 = "Pizza";
	int iPos = buscarPorNombre(aRanking, sBuscado1, iCb);
	cout << "(a) '" << sBuscado1 << "': ";
	if(iPos != -1){
		cout << "puesto " << iPos << " (" << iCb << " comparaciones)" << endl;
	}
	else{
		cout << "no existe (" << iCb << " comparaciones)" << endl;
	}
	iPos = buscarPorNombre(aRanking, sBuscado2, iCb);
	cout << "(a) '" << sBuscado2 << "': ";
	if(iPos != -1){
		cout << "puesto " << iPos << " (" << iCb << " comparaciones)" << endl;
	}
	else{
		cout << "no existe (" << iCb << " comparaciones)" << endl;
	}
	iPos = buscarMenorLimite(aRanking, iCb);
	cout << "(b) Primer plato con ingreso < S/ " << kLimite << ": ";
	if(iPos != -1){
		cout << aRanking[iPos - 1].sNombre << " en el puesto " << iPos << " (" << iCb << " comparaciones)" << endl;
	}
	else{
		cout << "ninguno (" << iCb << " comparaciones)" << endl;
	}

	// 5. Conteos y escenarios extra
	cout << "\n=== 5. COMPARACIONES, INTERCAMBIOS Y PASADAS ===" << endl;
	cout << "Lista original -> Comparaciones: " << iComp << " | Intercambios: " << iInterc << " | Pasadas: " << iPasadas << endl;

	Plato aYaOrdenado[kN];
	Plato aInvertido[kN];
	copiar(aRanking, aYaOrdenado);
	for(int i = 0; i < kN; i++){
		aInvertido[i] = aRanking[kN - 1 - i];
	}
	probar("Escenario: ya ordenado", aYaOrdenado);
	probar("Escenario: invertido", aInvertido);

	return 0;
}