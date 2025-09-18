#programa2
#paloma_guadalupe_cibrian_ramos
continuar="S"
ciudades=[]
while continuar.upper()!="N":
    ciudad=input("escribe el nombre de una ciudad")
    ciudades.append(ciudad)
    continuar=input("¿deseas continuar?[S][n]")
print("lista de ciudades ingresadas")
for c in ciudades:
    print(c)