# Leer un número entero
v_n = int(input("Ingresa un número entero: "))

# Mostrar la tabla de multiplicar del 1 al 10
print(f"\nTabla de multiplicar del {v_n}:")
for v_i in range(1, 11):
    print(f"{v_n} x {v_i} = {v_n * v_i}")
