#Definir cuantos cms = pgs
def cms_a_pgs(cms):
    pgs = cms / 2.54
    return pgs

 # Paso 1: solicitar entrada al usuario 
cms = float(input("Por favor, ingrese las medidas de los muebles en cms: "))
    # Paso 2: llamar a la función para convertir cms a pgs
pgs = cms_a_pgs(cms)

    # Paso 3: mostrar el resultado
print(f"Las medidas de los muebles en pulgadas son: {pgs:.2f} pgs")

 #Fin del programa
