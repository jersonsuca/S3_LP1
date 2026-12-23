#include <iostream>

void imprimirNumeros(int iInicio, int iFin); // Declaración de prototipo

int main() {
    imprimirNumeros(1, 10);
    return 0; //falta
}

// ImprimirNumeros (int inicio, int fin)
void imprimirNumeros(int iInicio, int iFin) { //funcion
    for (int i = iInicio; i <= iFin; ++i) {
        std::cout << i << " ";
    }
    std::cout << std::endl;
}