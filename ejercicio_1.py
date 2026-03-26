# Mi información personal

# 1. Nombre (cadena de texto - string)
nombre = "Anthony David"

# 2. Edad (entero - int)
edad = 25

# 3. Altura en metros (flotante - float)
altura = 1.66

# 4. ¿Es estudiante? (booleano - bool)
es_estudiante = True

# Mostramos los valores
print("Nombre:", nombre)
print("Edad:", edad)
print("Altura:", altura)
print("¿Es estudiante?:", es_estudiante)



# Edad y años futuros

# Edad actual
edad = 20

# Sumar 5 años más
edad_futura = edad + 5

# Mostrar resultados
print("Edad actual:", edad)
print("Edad en 5 años:", edad_futura)



#Cálculo de total de libros

# Cantidad de libros en casa
libros_en_casa = 30

# Libros que se compraron
libros_comprados = 10

# Total de libros
total_libros = libros_en_casa + libros_comprados

print("Total de libros:", total_libros)



# Precio de productos

# Precio de un producto
precio = 12.50

# Cantidad de productos
cantidad = 2

# Total a pagar
total = precio * cantidad

print("Total a pagar:", total)



# Calificación promedio

# Notas de un estudiante
nota1 = 8.5
nota2 = 9.0
nota3 = 7.3
nota4 = 6.7

# Promedio
promedio = (nota1 + nota2 + nota3 + nota4) / 4

print("Promedio final:", promedio)



# ¿Es mayor de edad?

edad = 17

# Verificación manual sin condicionales
mayor_de_edad = False  # Asumimos que no

print("¿Es mayor de edad?:", mayor_de_edad)



# Encender una luz

luz_encendida = False

print("¿La luz está encendida en el laboratorio #5 de Computacion?", luz_encendida)



#Concatenación de nombres

nombre = "Carlos"
apellido = "Ramírez"

nombre_completo = nombre + " " + apellido

print("Nombre completo:", nombre_completo)



# Repetir un mensaje

mensaje = "Analisis de Sistemas "

# Repetimos 3 veces el mensaje
saludo = mensaje * 3

print("Saludo repetido:", saludo)



#Convertir de int a float

numero_entero = 10

# Casting de entero a flotante
numero_flotante = float(numero_entero)

print("Número flotante:", numero_flotante)



#Convertir de float a int

precio = 19.99

# Conversión a entero (pierde los decimales)
precio_entero = int(precio)

print("Precio entero:", precio_entero)



#El radio debe de ser su clave

# Definimos una constante (por convención)
PI = 3.14159

# Usamos la constante para calcular el área de un círculo
radio = 5
area = PI * radio * radio

print("Área del círculo:", area)



#Cálculo de salario con bono e impuesto

SALARIO_BASE = 3500.00       # Salario mensual en quetzales
BONO_PRODUCTIVIDAD = 500.00  # Bono mensual fijo
IMPUESTO = 0.12              # 12% de impuesto sobre el salario total

# Datos del empleado
nombre_empleado = "Lucía González"
es_empleado_fijo = True

# Cálculo del salario bruto (salario base + bono)
salario_bruto = SALARIO_BASE + BONO_PRODUCTIVIDAD

# Cálculo del descuento por impuestos
descuento = salario_bruto * IMPUESTO

# Cálculo del salario neto
salario_neto = salario_bruto - descuento

# Mostrar información
print("Nombre del empleado:", nombre_empleado)
print("¿Empleado fijo?:", es_empleado_fijo)
print("Salario base:", SALARIO_BASE)
print("Bono de productividad:", BONO_PRODUCTIVIDAD)
print("Salario bruto:", salario_bruto)
print("Descuento por impuesto:", descuento)
print("Salario neto:", salario_neto)