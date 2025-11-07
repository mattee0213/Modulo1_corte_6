


while True: # esto no sirve para decir que si esto es verdader siga con el codigo si no con el break para el codigo

     ProductName=input('ingresa el nombre del producto: ')

     if ProductName : 
          break # detiene el codigo 
     else : # si no se cumple ninguna de las anteriores salta este error 
          print('has cometido un eror vuleve a intentarlo ')

while True: 
    try: # es la clave para que salte el error
        price=float(input('ingresa el precio del producto: '))
    

        if price >=0: # si el numero ingresado no es mayor que 0 le salta el error
          break
        else :# si el numero ingresado no es mayor que 0 le salta el error
          print('has cometido un eror vuleve a intentarlo ')
    except ValueError: # es alguna de los errores que no permite ingresar letras.
        print('no se aceptan letras en esta casilla vuelve a intantarlo: ')
    
while True: 
    try:

        amount=int(input('iingresa la cantidad del producto: '))
   
        if amount >=0 : # si el numero ingresado no es mayor que 0 le salta el error
          break
        else : # si no se cumple ninguna de las anteriores salta este error 
          print('has cometido un eror vuleve a intentarlo ')
    except ValueError:# es alguna de los errores que no permite ingresar letras.
        print('en este campo no se aceptan letras vuelve a intentarlo')

calculete_price=(price*amount)# calcula el precio y la cantidad y lo muntiplica y lo guarda en la variable calculate_price

print("tu producto",ProductName,"y el precio de tu producto es",price,"y tu precio total es de",calculete_price,"\nCANTIDAD:",amount)


# el aplicatico sirve para que el usuario sepa cual es el nombre del prodcuto, precio unitario y el total de la suma del producto que se llevo









