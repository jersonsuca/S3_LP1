// Programa: Compatibilidad Sanguinea (version con bandera bool y string)
// Funcion : Solicita el tipo de sangre del donante y receptor (8 tipos), determina si la donacion es compatible con switch anidados y una bandera bool, y muestra el resultado unificado al final usando string.
#include <iostream>
#include <string>
using namespace std;

int main() {
    int iOpcionDonante, iOpcionReceptor;
    string sDonante, sReceptor;
    bool bCompatible = false;

    cout << "=== Consulta de Compatibilidad Sanguinea ===\n\n";
    cout << "Tipos de sangre disponibles:\n";
    cout << "1. O-\n2. O+\n3. A-\n4. A+\n5. B-\n6. B+\n7. AB-\n8. AB+\n\n";

    cout << "Seleccione el tipo de sangre del DONANTE: ";
    cin >> iOpcionDonante;
    cout << "Seleccione el tipo de sangre del RECEPTOR: ";
    cin >> iOpcionReceptor;

    switch (iOpcionDonante) {
        case 1: sDonante = "O-"; bCompatible = true; break;
        case 2:
            sDonante = "O+";
            switch (iOpcionReceptor) {
                case 2: case 4: case 6: case 8: bCompatible = true; break;
                default: bCompatible = false;
            }
            break;
        case 3:
            sDonante = "A-";
            switch (iOpcionReceptor) {
                case 3: case 4: case 7: case 8: bCompatible = true; break;
                default: bCompatible = false;
            }
            break;
        case 4:
            sDonante = "A+";
            switch (iOpcionReceptor) {
                case 4: case 8: bCompatible = true; break;
                default: bCompatible = false;
            }
            break;
        case 5:
            sDonante = "B-";
            switch (iOpcionReceptor) {
                case 5: case 6: case 7: case 8: bCompatible = true; break;
                default: bCompatible = false;
            }
            break;
        case 6:
            sDonante = "B+";
            switch (iOpcionReceptor) {
                case 6: case 8: bCompatible = true; break;
                default: bCompatible = false;
            }
            break;
        case 7:
            sDonante = "AB-";
            switch (iOpcionReceptor) {
                case 7: case 8: bCompatible = true; break;
                default: bCompatible = false;
            }
            break;
        case 8:
            sDonante = "AB+";
            switch (iOpcionReceptor) {
                case 8: bCompatible = true; break;
                default: bCompatible = false;
            }
            break;
        default: cout << "\nOpcion de donante invalida.\n"; return 1;
    }

    switch (iOpcionReceptor) {
        case 1: sReceptor = "O-"; break;
        case 2: sReceptor = "O+"; break;
        case 3: sReceptor = "A-"; break;
        case 4: sReceptor = "A+"; break;
        case 5: sReceptor = "B-"; break;
        case 6: sReceptor = "B+"; break;
        case 7: sReceptor = "AB-"; break;
        case 8: sReceptor = "AB+"; break;
        default: cout << "\nOpcion de receptor invalida.\n"; return 1;
    }

    cout << "\n--- Resultado ---\n";
    cout << "Donante: " << sDonante << "\n";
    cout << "Receptor: " << sReceptor << "\n";

    if (bCompatible)
        cout << "Compatibilidad: SI, la donacion es compatible.\n";
    else
        cout << "Compatibilidad: NO, la donacion NO es compatible.\n";

    return 0;
}
