# promedios de duracion
otros_cursos_min = 2.5
otros_cursos_pro = 4
otros_cursos_max = 7

dalto_curso = 1.5

# diferencias de duracion
diferencia_con_min = 100 - dalto_curso / otros_cursos_min * 100
print(f"el curso de dalto dura un {diferencia_con_min}% menos que el mas rapido")

diferencia_con_max = 100 - dalto_curso * 1000 // otros_cursos_max / 10
print(f"el curso de dalto dura un {diferencia_con_max}% menos que el mas lento")

diferencia_con_pro = 100 - dalto_curso / otros_cursos_pro * 100
print(f"el curso de dalto dura un {diferencia_con_pro}% menos que el promedio")


# Duracion de material crudo
crudo_dalto = 3.5
crudo_promedio = 5

tiempo_vacio_promedio = 100 - otros_cursos_pro * 1000 // crudo_promedio / 10
print(f"un curso promedio elimina un {tiempo_vacio_promedio}% de tiempo vacio")

tiempo_vacio_dalto = 100 - dalto_curso * 1000 // crudo_dalto / 10
print(f"un curso promedio elimina un {tiempo_vacio_dalto}% de tiempo vacio")


# diferencia si los cursos duran 10 horas
print(f"ver 10 horas de este curso equivale a ver {otros_cursos_pro * 100 // dalto_curso / 10} horas de otros cursos")
print(f"ver 10 horas de otros curso equivale a ver {dalto_curso * 100 // otros_cursos_pro / 10} horas de este curso")