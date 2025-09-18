#programa1
#paloma_guadalupe_cibrian_ramos
continuar="S"
calificaciones=[]
while continuar.upper() !="N":
    nota=float(input("escribe una calificacion"))
    calificaciones.append(nota)
    continuar=input("¿deseascontinuar[S][n]?")
if len(calificaciones)>0:
    promedio=sum(calificaciones)/len(calificaciones)
    print("el promedio de calificaciones es:",promedio)
else:
    print("no se ingresaron calificaciones")