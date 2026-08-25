# Operaciones entre numeros flotantes

def operacion(n1,n2,operando):
    if(operando == "+"):
        aux1 = destransformar(n1)
        aux2 = destransformar(n2)
        resultado = (aux1 + aux2)
        resultado = transformar(str(int(resultado)))
        return resultado
    
    elif(operando == "-"):
        aux1 = destransformar(n1)
        aux2 = destransformar(n2)
        resultado = (aux1 - aux2)
        resultado = transformar(str(int(resultado)))
        return resultado
    
    elif(operando == "*"):
        aux1 = destransformar(n1)
        aux2 = destransformar(n2)
        resultado = (aux1 * aux2)
        resultado = transformar(str(int(resultado)))
        return resultado
    elif(operando == "/"):
        aux1 = destransformar(n1)
        aux2 = destransformar(n2)
        resultado = (aux1 / aux2)
        resultado = transformar(str(int(resultado)))
        return resultado
    else:
        print("Operando ingresado inválido...")

def transformar(n): #Transforma un numero a punto flotante
    c = len(n) - 1  #cifras significativas 
    b = 10 # Base
    a = float(n) / (b**c) # Numero simplificado
    return a,b,c,n

def destransformar(nTransformado): #
    n = nTransformado[0] * (nTransformado[1]**nTransformado[2])
    return n

n1 = transformar(input("Ingrese el primer numero..."))
n2 = transformar(input("Ingrese el segundo numero..."))
operando = input("Ingrese la operacion(+,-,*,/)...")
cifras_significativas = 2


print(n1)
print(n2)

y = operacion(n1,n2,operando)
print(y)


