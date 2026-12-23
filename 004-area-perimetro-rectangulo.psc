Algoritmo AreaYPerimetroRectangulo
    Definir rBase, rAltura, rArea, rPerimetro Como Real
    
    Escribir "Ingrese la base del rectángulo:"
    Leer rBase
    
    Escribir "Ingrese la altura del rectángulo:"
    Leer rAltura
    
    rArea <- rBase * rAltura
    rPerimetro <- 2 * (rBase + rAltura)
    
    Escribir "El área del rectángulo es: ", rArea
    Escribir "El perímetro del rectángulo es: ", rPerimetro
FinAlgoritmo