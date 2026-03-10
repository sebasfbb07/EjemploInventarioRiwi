nombre=input("Ingrese el nombre del producto:  " )                        

while True:
    try:
        
        precio=float(input("Ingrese el precio del producto:  ")) 
        
        break
    except ValueError:
        print("Error: Por favor, ingrese un valor numérico válido para precio.")                         


while True:
    try:
       
        cantidad=int(input("Ingrese la cantidad del producto:  "))
        break
    except ValueError:
        print("Error: Por favor, ingrese un valor numérico válido para cantidad.")                         




subtotal=precio*cantidad
print(" El subtotal es:", subtotal)

