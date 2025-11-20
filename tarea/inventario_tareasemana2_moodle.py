productos={}

while True :
    try:
        eleccion=int((input('digita la opcion que quieres realisar:\n 1.agregar producto\n 2.mostar inventario\n 3.calcular total\n 4.salir\n')))

        if eleccion == 1:
            agregar=input('escribe el nombre que quieres ingresar: ')
            precio=float(input('ingresa el  precio del producto: '))
            cantidad=int(input('ingresa la cantidad que deseas comprar: '))
            print(type(cantidad))
            productos[agregar]  = {"precio" : precio , "cantidad" : cantidad}
    
        elif eleccion == 2:
            try :
                if len(productos) == 0:
                      print (' vuleve a intentarlo')
                      #queria utilizar raise pero me detiene el bucle y no me vuelve a preguintar. entonces 
                      # utilice el print para que lanzara el mensaje y no me detenga el bucle y vuelva al menu
            
                for nombre,datos in productos.items():
                    print(f"el nombre de tu producto es {nombre}, precio {datos['precio']}, cantidad : {datos['cantidad']}")
         
                print('el inventario esta  vaciio')
            except ValueError :
              print('el inventario esta vacio')
            
                                
        
        elif eleccion == 3:
                
                for nombre,datos in productos.items():
                    print(f"el nombre de tu producto es {nombre}, precio {datos['precio']}, cantidad : {datos['cantidad']}")
               
                total=0.0
                for nombre,datos in productos.items():
                    total += datos['precio'] * datos ['cantidad']
                print(f"El total de todos los productos es: {total}")
        else:
             print('muchas gracias por su compra vuelva pronto')
             break
    except ValueError :
         print('el campo no acepta cadenas de texto vuelve a intentaro')
        
  
         


   
    
 

   
    
    

