#programa5
#paloma_guadalupe_cibrian_ramos
meses=[]
while True:
    mes=input("escribe el nombre de un mes (O´ninguno´para terminar)")
    if mes.lower()=="ninguno":
        break
    meses.append(mes)
print("meses ingresados")
for m in meses:
    print(m)