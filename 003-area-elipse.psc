Proceso CalcularAreaElipse
    Definir rSemiEjeA, rSemiEjeB, rArea Como Real
    
    Escribir "Ingrese el valor del semieje mayor (a): "
    Leer rSemiEjeA
    
    Escribir "Ingrese el valor del semieje menor (b): "
    Leer rSemiEjeB
	
    rArea <- PI * rSemiEjeA * rSemiEjeB
    
    Escribir "El área de la elipse es: ", rArea
FinProceso