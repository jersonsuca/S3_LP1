try:
    v_n = int(input("Ingresa un número entero: "))
    
    print(f"\n--- Tabla de multiplicar del {v_n} ---")
    for v_i in range(1, 11):
        print(f"{v_n} x {v_i} = {v_n * v_i}")
        
except ValueError:
    print("Por favor, ingresa un número entero válido.")
