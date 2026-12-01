# Autor: Gloria Natalia Quevedo Hernández
# Curso: Fundamentos de programamación
# Problema 5 - Control de horas trabajadas

def calcular_horas_semanales(horas):
    return sum(horas)

def clasificar_jornada(total_horas):
    if total_horas > 40:
        return "sobretiempo"
    else:
       return "horario estandar"

# Matriz con los recursos y horas trabajadas
recursos = [
    ["Ana",8,8,9,8,8],
    ["Carlos",9,9,8,9,8],
    ["Maria", 7,8,7,8,7],
    ["Pedro",10,9,9,8,9]
]

print("REPORTE DE HORAS TRABAJADAS")
print("-" * 40)

for recurso in recursos:
    nombre = recurso[0]
    horas = recurso[1:]

    total = calcular_horas_semanales(horas)
    clasificacion = clasificar_jornada(total)

    print(f"Nombre:  {nombre}")
    print(f"total horas semanales: {total}") 
    print(f"clasificacion: {clasificacion}")
    print("-" * 40)
