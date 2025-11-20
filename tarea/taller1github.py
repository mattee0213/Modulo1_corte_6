# ------------------------------NIVEL 1--------------------------

# 1.Hola usuario: pide al usuario su nombre y edad. Luego imprime un mensaje: "Hola [nombre], tienes [edad] años."

# name=input('escribe tu nombre')
# age=int((input('escribe tu edad')))
# print("hola",name,"tu edad es :", age)




# 2.Suma de dos números.
# x=float(input('ingresa un numero:' ))
# b=float(input('ingresa un numero:' ))
# print('tu suma es de',x+b)

# 3.Área del triángulo.

# base=float(input("ingresa la altura de alguno de los lados de tu triangulo: "))
# high=float(input("ingresa la base de tu triangulo"))
# print("el area de tu triangulo es de ",(base*high)/2)

# 4.Conversor de grados Celsius a Fahrenheit.
 
# grad=float(input("ingresa tus grados en celcius: "))

# gradFahern= (grad*9/5)+32

# print("Tus grados en fahrenheit es de : ",gradFahern)


# 5.Tipo de dato: usar type() para mostrar el tipo de cada variable.

# x=1
# W="mateo"
# v=(True)
# y=1.34

# print(type(x))  
# print(type(W))  
# print(type(v))  
# print(type(y))  

# E6.dad futura: pide la edad actual y muestra cuántos años tendrá el usuario dentro de 10 años.

# YearBirth=int(input("ingresa el año en el que naciste: "))
# currentYear=int(input("ingresa tu año actual: "))

# year= currentYear-YearBirth

# print("tus años actuales son: ",year)

# sum=year+10
# print("y tus años despues de 10 años: ", sum)



#  ---------------------------NIVEL 2--------------------------------

# 1.Mayor de edad.
# age=int(input("ingresa tu edad: "))

# if age >=18:
#     print("eres mayor de edad")
# elif age <=0:
#     print("numero invalido: ")
    
# else:
#     print("no eres mayor de edad")
    
  

# 2.Número positivo, negativo o cero.

# num=float(input("ingresa un numero entero puede ser negativo o positivo: "))

# if num >=0:
#     print('tu numero es positivo')
# else:
#     print('tu numero es negativo') 

# 3.Par o impar.
# num=int(input('ingresa un numero y te ayudare a clasificarlo como PAR/INPAR: '))

# if num %2 ==0 :
#     print('tu numero es par')
# else:
#     print ('tu numero es inpar: ')

# 4.Calculadora básica con +, -, *, /.
# name=input('ingresa tu nombre: ')
# num1=float(input('ingresa un numero: '))
# num2=float(input('ingresa un segundo numero: '))
# calculate=input(f"dime {name} que deseas hacer""\n1.sumar\n2.restar\n3.multiplicar\n4.diviidir\n5.potenciar\n")


# if calculate == "1":
#     print('tu suma es: ',num1+num2)
# elif calculate == "2":
#     print('tu resta es: ',num1-num2)
# elif calculate == "3":
#     print('tu multiplicacion es: ',num1*num2)
# elif calculate == "4":
#     print('tu divicion es: ',num1/num2)
# elif calculate == "5":
#     print('tu potencia es: ',num1**num2)
# else:
#     print('no escogiste ninguna opcion valida....')
    

# 5.Clasificador de notas (Excelente, Aprobado, Reprobado).
# print('INGRESA TUS NOTAS Y SE TE ARA UN PROMEDIO DE 0 HASTA 10 DONDE DE 0.0/6.9 SERA REPROBADO\n' \
# 'DE 7.0/8.5 SERA APROBADO Y DE 8.6-/10.0 SERA EXELENTE...')
# note1=float(input('ingresa tu primer nota: '))
# note2=float(input('ingresa tu segunda nota: '))
# note3=float(input('ingresa tu tercera nota: '))
# note4=float(input('ingresa tu cuarta nota: '))
# note5=float(input('ingresa tu quinta nota: '))

# overallgrade= (note1+note2+note3+note4+note5)/5

# if overallgrade>=8.6 and overallgrade == 10:
#     print('tu promedio es= ',overallgrade,' EXELENTE ')
# elif overallgrade >= 7.0 and overallgrade <=8.5:
#     print('tu nota es=',overallgrade,' APROBADO ')
# elif overallgrade == 0 or overallgrade <= 6.9:
#     print('tu nota es=',overallgrade,' REPROBADO ')
# else:
#     print('esta por fuera del rango de notas...')

# 6.Comparador de tres números: mayor y menor

# num1=int(input('ingresa un numero: '))
# num2=int(input('ingresa un numero: '))
# num3=int(input('ingresa un numero: '))

# if num1 > num2 and num1 > num3 :
#     print(num1,'es mayor')
# elif num2 > num1 and num2 > num3:
#      print(num2,'es mayor')
# else :
#      print(num3,'es mayor')

# -----------------------------NIVEL 3 --------------------------------------


# 1.Contar del 1 al 10.
# for i in [1,2,3,4,5,6,7,8,9,10]:
#     print(i)

# i=1
# while i <=5:
#     print(i)
#     i=i+1

# 2.Sumatoria del 1 al n.

# num=int(input('escribe cuantos numeros quieres sumar: '))

# while num <= num:
#     print(num)
#     num= num+num




# 3.Tabla de multiplicar.

# num=int(input("ingresa un numero que quieras multiplicar de 1 hasta 10: ")) # la variable num guarda el valor que ingresa el usuario con la condicional input

# for i in range(1,11):   # lo que hacemso es que for va a buscar la letra i popr todas las posiciones del 1 hasta el 10
#     # por que el 11 no se cuenta.
#     multiplicar= num*i # aca guardamos en una variable la multiplicacion donde multiplica el numero ingresado por el usuario
#     # y lo multiplica por i y el i como recorre por todas las posiciones del 1 hasta el 10 multiplica el numero por 1 hasta que llegue hasta el 10

#     print(num ,"x", i,"=", multiplicar) 




# 4.Contador regresivo con while.

# regresive = 10 # guardamos la variable con el numero 10 para que el while comiienze desde el numero 10

# while regresive >=0 : # lo qeu hacemos es que si la variable que contiene el numero 10 es mayor igual a 0 se ejecute lo que esta dentro del whil
#     print(regresive)# lo que hacemos es imprimir el resultado 

#     regresive -=1 # lo qeu hacemos aca es coger otra ves la variable despues de que el while la comparo y va buscano el numero posicion 
#     # por posicion hasta ponerlo igual a 10 para que el ciclo pare

# # 5.Adivina el número (usar random).

# import random # importamos la funcion ramdon 

# num= random.randint (1,50) # random.randint es para que por cada ejecusion tome un valor diferente
# print ('estoy pensando en un  nuemro del 1 al 50:') 

# while True: # mientras sea verdadero se ejecute lo que esta adentro 
#     entrada=input('tu intentos: ') # guarda el numero que ingresa el usuario

#     try: # es un parametro de error
#         intentos=int(entrada) # creamos una nueva variable para convertir entrada en un numero entero 
#     except ValueError: # lo utilizamos para que no deje ingresar letras solo numeros
#         print(' solo se pueden ingresar numeros: ')
#         continue # no para el while y sigue ejecutando

 

#     if intentos == num : # si la variable intentos es igual a numero ramdon ejecuta lo que esta en el prtin
#         print ( ' tu numero es correcto', intentos)
#         break
#     elif  intentos < num : # si no intentos es menor que numero ejecura lo que esta en el print
#         print('tu numero es muy bajo intenta con un numero mas alto: ')

#     else: # no si ejecuta lo que esta en el pritn 
#         print(' tu numero es muy alto escribe un numro mas bajo: ')#
    
    




# # 6.Sumar hasta que el usuario escriba 0.


# suma=0

# while True:
#     suma1=int(input('ingreasa un numero que quieras sumar: '))
#     if suma1 == 0 :
#         break
#     suma+=suma1
# print('tu resultado es:', suma)

# 1.Sistema de calificaciones.
 
# calificaciones= ()

# total=[]

# parcial = lambda examen : examen * 20/100
# casa = lambda tareas : tareas * 30 / 100
# clase= lambda TrabajoClase : TrabajoClase * 50 / 100



# while True:
#     notas= input('ingresa ealguna de las opciones : \n1.examen\n 2.tareas \n 3.trabajoclase\n 4.ver resultado\n 5.salir\n')

#     if notas == '1':
#         examen= (float(input('ingresa tu nota: ')))
#         resultado= parcial(examen)
#         total.append(resultado)
#     if notas == '2':
#         tareas= (float(input('ingresa tu nota: ')))
#         resultado= casa(tareas) 
#         total.append(resultado)
#     if notas == '3':
#         TrabajoClase= (float(input('ingresa tu nota: ')))
#         resultado= clase(TrabajoClase)
#         total.append(resultado) 
#     if notas =="4" :
#         suma= sum(total) / len(total)
#         print('el promedio de tus notas es de : ', suma)
#     #    for i in range(len(total)):
#     #         recorrido = total  [i] 
#     if notas =="5" :
#      break

    
        # def tipoNotas(calificaciones):
        #     examen = examen *0.2
        #     tareas = calificaciones *0.3
        #     TrabajoClase= calificaciones *0.5
        #     return examen,tareas,TrabajoClase


# 2.Carrito de compras.

canasta=[]
cantidades=[]
while True:
    prodcuto= input('ingresa el nombre del producto que quieres comprar: ')
    canasta.append(prodcuto)
    try:
        cantidad = int(input('ingresa la cantidad del producto que quieres comprar: '))
        cantidad.appen(cantidades)
        salir=int(input('ingresa 0 para SALIR: '))
    except ValueError:
        if salir == 0:
            break





# 3.Cajero automático.
# 4.Gestión de estudiantes (mini base de datos).
#5. Calculadora avanzada (usar funciones).
# 6.Agenda de contactos (lista de diccionarios).
      
        
           
      

# multiplo de 3 fizz y multiplo de 5 buzz y cuando sea multiplo de los dos imprimir fizz buzz


# for i in range(1,101):
#     if i % 3 == 0 and i % 5 == 0 :
#         print('fizz-buzz')
#     elif i % 3 == 0 :
#         print('fizz')
#     elif i % 5 == 0 :
#         print('buzz')
#     else:
#         print (i)