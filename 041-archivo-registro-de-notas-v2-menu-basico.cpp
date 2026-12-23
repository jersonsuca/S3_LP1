#include <iostream>
#include <fstream>
#include <string>
#include <iomanip>
#include <sstream>
#include <cstdlib>

using namespace std;

const string kArchivo = "notas.txt";

// Lee una linea completa; si se cierra la entrada, termina el programa
string leerLinea(const string &sMensaje) {
    string sTexto;
    cout << sMensaje;
    if (!getline(cin, sTexto)) {
        cout << endl;
        exit(0);
    }
    return sTexto;
}

// Pide un texto no vacio
string leerTexto(const string &sMensaje) {
    string sTexto;
    do {
        sTexto = leerLinea(sMensaje);
    } while (sTexto.empty());
    return sTexto;
}

// Pide un numero dentro de un rango
double leerNumero(const string &sMensaje, double dMinimo, double dMaximo) {
    while (true) {
        stringstream fSs(leerLinea(sMensaje));
        double dValor;
        char cSobra;
        if (fSs >> dValor && !(fSs >> cSobra) && dValor >= dMinimo && dValor <= dMaximo)
            return dValor;
        cout << "Dato no valido. Ingresa un valor entre "
             << dMinimo << " y " << dMaximo << endl;
    }
}

// Pide un numero entero dentro de un rango
int leerEntero(const string &sMensaje, int iMinimo, int iMaximo) {
    while (true) {
        double dValor = leerNumero(sMensaje, iMinimo, iMaximo);
        if (dValor == static_cast<int>(dValor))
            return static_cast<int>(dValor);
        cout << "Debe ser un numero entero" << endl;
    }
}

bool tieneDatos() {
    ifstream fArchivo(kArchivo);
    return fArchivo && fArchivo.peek() != ifstream::traits_type::eof();
}

void escribirCabecera(ofstream &fArchivo) {
    fArchivo << left << setw(20) << "Nombres"
            << setw(15) << "A. Paterno"
            << setw(15) << "A. Materno"
            << setw(8)  << "Edad"
            << setw(8)  << "Nota" << endl;
    fArchivo << string(66, '-') << endl;
}

void ingresarRegistros(ofstream &fArchivo) {
    int iCantidad = leerEntero("Cuantos registros deseas guardar?: ", 1, 100);

    for (int i = 1; i <= iCantidad; i++) {
        cout << "\n--- Registro " << i << " ---" << endl;
        string sNombres  = leerTexto("Nombres: ");
        string sAPaterno = leerTexto("A. Paterno: ");
        string sAMaterno = leerTexto("A. Materno: ");
        int iEdad        = leerEntero("Edad: ", 1, 120);
        double dNota     = leerNumero("Nota (0 a 20): ", 0, 20);

        // substr recorta textos largos para no desalinear las columnas
        fArchivo << left << setw(20) << sNombres.substr(0, 19)
                << setw(15) << sAPaterno.substr(0, 14)
                << setw(15) << sAMaterno.substr(0, 14)
                << setw(8)  << iEdad
                << setw(8)  << dNota << endl;
    }
    cout << "\nRegistros guardados en " << kArchivo << endl;
}

// Crea el archivo desde cero
void escribirArchivo() {
    if (tieneDatos()) {
        string sR = leerLinea("Se borraran los registros anteriores. Continuar? (s/n): ");
        if (sR != "s" && sR != "S") {
            cout << "Operacion cancelada" << endl;
            return;
        }
    }

    ofstream fArchivo(kArchivo);
    if (!fArchivo) {
        cout << "No se pudo abrir el archivo" << endl;
        return;
    }
    escribirCabecera(fArchivo);
    ingresarRegistros(fArchivo);
}

// Muestra el contenido del archivo
void leerArchivo() {
    ifstream fArchivo(kArchivo);
    if (!fArchivo || !tieneDatos()) {
        cout << "Todavia no hay registros" << endl;
        return;
    }

    cout << "\n--- Contenido de " << kArchivo << " ---\n" << endl;
    string sLinea;
    while (getline(fArchivo, sLinea))
        cout << sLinea << endl;
}

// Agrega registros al final sin borrar los anteriores
void agregarRegistros() {
    bool bExiste = tieneDatos();

    ofstream fArchivo(kArchivo, ios::app);
    if (!fArchivo) {
        cout << "No se pudo abrir el archivo" << endl;
        return;
    }
    if (!bExiste)
        escribirCabecera(fArchivo);
    ingresarRegistros(fArchivo);
}

int main() {
    int iOpcion;

    do {
        cout << "\n===== REGISTRO DE NOTAS =====" << endl;
        cout << "1. Escribir (crear archivo nuevo)" << endl;
        cout << "2. Leer registros" << endl;
        cout << "3. Agregar registros" << endl;
        cout << "4. Salir" << endl;
        iOpcion = leerEntero("Elige una opcion: ", 1, 4);

        switch (iOpcion) {
            case 1: escribirArchivo();  break;
            case 2: leerArchivo();      break;
            case 3: agregarRegistros(); break;
            case 4: cout << "Hasta luego" << endl; break;
        }
    } while (iOpcion != 4);

    return 0;
}