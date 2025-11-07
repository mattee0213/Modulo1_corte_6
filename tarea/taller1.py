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
# 4.Contador regresivo con while.
# 5.Adivina el número (usar random).
# 6.Sumar hasta que el usuario escriba 0.
