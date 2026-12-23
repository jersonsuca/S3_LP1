Algoritmo CalcularElIgvDeUnProducto
    Definir rPrecio, rIgv, rPrecioFinal Como Real
    
    Escribir "Ingrese el precio del producto:"
    Leer  rPrecio
	
	rIgv <- rPrecio * (18 / 100)
	rPrecioFinal <- rPrecio + rIgv
    
    Escribir "El precio del producto es:", rPrecio
    Escribir "El IGV del producto es: ", rIgv
	Escribir "El precio final del producto es: ", rPrecioFinal
FinAlgoritmo
