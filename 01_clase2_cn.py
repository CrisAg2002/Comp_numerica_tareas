# Ejercicio de punto flotante

# Entrada
x = input("") # Numero a transformar
print(f"Numero a transformar: {x}")

c = len(x) - 1  #cifras significativas 
b = 10 # Base
a = float(x) / (b**c) # Numero simplificado

# Salida
#y = f"{a}x{b}^{c} \nA={a}\nB={b}\nC={c}"
y = {
    "A": a,
    "B": b,
    "C": c,
    "X": x
}
print(y)