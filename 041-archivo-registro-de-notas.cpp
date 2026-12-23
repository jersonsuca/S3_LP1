#include <iostream>
#include <fstream>
#include <string>
#include <iomanip>
#include <sstream>
#include <cstdlib>
#include <cstdio>
#include <cctype>
#include <vector>

using namespace std;

const string kArchivo = "notas.txt";
const double kNotaAprobatoria = 10.5;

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

// Pide los datos de un alumno y devuelve la fila con formato
string pedirRegistro() {
    string sNombres  = leerTexto("Nombres: ");
    string sAPaterno = leerTexto("A. Paterno: ");
    string sAMaterno = leerTexto("A. Materno: ");
    int iEdad        = leerEntero("Edad: ", 1, 120);
    double dNota     = leerNumero("Nota (0 a 20): ", 0, 20);

    // substr recorta textos largos para no desalinear las columnas
    stringstream fFila;
    fFila << left << setw(20) << sNombres.substr(0, 19)
         << setw(15) << sAPaterno.substr(0, 14)
         << setw(15) << sAMaterno.substr(0, 14)
         << setw(8)  << iEdad
         << setw(8)  << dNota;
    return fFila.str();
}

void ingresarRegistros(ofstream &fArchivo) {
    int iCantidad = leerEntero("Cuantos registros deseas guardar?: ", 1, 100);

    for (int i = 1; i <= iCantidad; i++) {
        cout << "\n--- Registro " << i << " ---" << endl;
        fArchivo << pedirRegistro() << endl;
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

// Carga solo los registros (salta las 2 lineas de cabecera)
vector<string> cargarRegistros() {
    vector<string> aRegistros;
    ifstream fArchivo(kArchivo);
    string sLinea;
    int iNumero = 0;
    while (getline(fArchivo, sLinea))
        if (++iNumero > 2 && !sLinea.empty())
            aRegistros.push_back(sLinea);
    return aRegistros;
}

// Reescribe el archivo usando uno temporal, para no perder datos si falla
bool guardarRegistros(const vector<string> &aRegistros) {
    const string kTemporal = "notas.tmp";
    ofstream fArchivo(kTemporal);
    if (!fArchivo)
        return false;
    escribirCabecera(fArchivo);
    for (size_t i = 0; i < aRegistros.size(); i++)
        fArchivo << aRegistros[i] << endl;
    fArchivo.close();
    if (!fArchivo)
        return false;
    remove(kArchivo.c_str());
    return rename(kTemporal.c_str(), kArchivo.c_str()) == 0;
}

// Muestra los registros numerados y devuelve la posicion elegida (-1 = cancelar)
int elegirRegistro(const vector<string> &aRegistros) {
    if (aRegistros.empty()) {
        cout << "Todavia no hay registros" << endl;
        return -1;
    }
    cout << endl;
    for (size_t i = 0; i < aRegistros.size(); i++)
        cout << setw(4) << right << i + 1 << ". " << aRegistros[i] << endl;
    return leerEntero("Numero de registro (0 para cancelar): ",
                      0, static_cast<int>(aRegistros.size())) - 1;
}

void borrarRegistro() {
    vector<string> aRegistros = cargarRegistros();
    int iPos = elegirRegistro(aRegistros);
    if (iPos < 0)
        return;

    cout << aRegistros[iPos] << endl;
    string sR = leerLinea("Borrar este registro? (s/n): ");
    if (sR != "s" && sR != "S") {
        cout << "Operacion cancelada" << endl;
        return;
    }
    aRegistros.erase(aRegistros.begin() + iPos);
    cout << (guardarRegistros(aRegistros) ? "Registro borrado"
                                         : "No se pudo guardar el archivo") << endl;
}

void modificarRegistro() {
    vector<string> aRegistros = cargarRegistros();
    int iPos = elegirRegistro(aRegistros);
    if (iPos < 0)
        return;

    cout << "\nIngresa los nuevos datos" << endl;
    aRegistros[iPos] = pedirRegistro();
    cout << (guardarRegistros(aRegistros) ? "Registro modificado"
                                         : "No se pudo guardar el archivo") << endl;
}

string aMinusculas(string sTexto) {
    for (size_t i = 0; i < sTexto.size(); i++)
        sTexto[i] = tolower(static_cast<unsigned char>(sTexto[i]));
    return sTexto;
}

// Busca por nombre o apellido, sin distinguir mayusculas
void buscarRegistro() {
    vector<string> aRegistros = cargarRegistros();
    if (aRegistros.empty()) {
        cout << "Todavia no hay registros" << endl;
        return;
    }
    string sBuscado = aMinusculas(leerTexto("Nombre o apellido a buscar: "));
    int iEncontrados = 0;
    for (size_t i = 0; i < aRegistros.size(); i++) {
        // los primeros 50 caracteres son nombres y apellidos
        if (aMinusculas(aRegistros[i].substr(0, 50)).find(sBuscado) != string::npos) {
            cout << aRegistros[i] << endl;
            iEncontrados++;
        }
    }
    cout << "Coincidencias: " << iEncontrados << endl;
}

// Promedio, nota mayor, nota menor y aprobados
void mostrarEstadisticas() {
    vector<string> aRegistros = cargarRegistros();
    double dSuma = 0, dMayor = 0, dMenor = 20;
    int iTotal = 0, iAprobados = 0;

    for (size_t i = 0; i < aRegistros.size(); i++) {
        if (aRegistros[i].size() <= 58)
            continue;
        double dNota = atof(aRegistros[i].substr(58).c_str());
        dSuma += dNota;
        if (dNota > dMayor) dMayor = dNota;
        if (dNota < dMenor) dMenor = dNota;
        if (dNota >= kNotaAprobatoria) iAprobados++;
        iTotal++;
    }
    if (iTotal == 0) {
        cout << "Todavia no hay registros" << endl;
        return;
    }
    cout << "\nAlumnos:      " << iTotal
         << "\nPromedio:     " << dSuma / iTotal
         << "\nNota mayor:   " << dMayor
         << "\nNota menor:   " << dMenor
         << "\nAprobados:    " << iAprobados
         << "\nDesaprobados: " << iTotal - iAprobados << endl;
}

int main() {
    int iOpcion;

    do {
        cout << "\n===== REGISTRO DE NOTAS =====" << endl;
        cout << "1. Escribir (crear archivo nuevo)" << endl;
        cout << "2. Leer registros" << endl;
        cout << "3. Agregar registros" << endl;
        cout << "4. Borrar registro" << endl;
        cout << "5. Modificar registro" << endl;
        cout << "6. Buscar registro" << endl;
        cout << "7. Estadisticas" << endl;
        cout << "8. Salir" << endl;
        iOpcion = leerEntero("Elige una opcion: ", 1, 8);

        switch (iOpcion) {
            case 1: escribirArchivo();  break;
            case 2: leerArchivo();      break;
            case 3: agregarRegistros(); break;
            case 4: borrarRegistro();      break;
            case 5: modificarRegistro();   break;
            case 6: buscarRegistro();      break;
            case 7: mostrarEstadisticas(); break;
            case 8: cout << "Hasta luego" << endl; break;
        }
    } while (iOpcion != 8);

    return 0;
}