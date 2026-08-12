#funcion para crear un grupo 

def registarGrupo(nombreGrupo, numneroIntegrantes):
    integrantes=[]
    print(f"Grupo creado: {nombreGrupo}")
    for _  in range (numneroIntegrantes):
        integrante={
            "nombre":input("Ingrese el nombre del integrante: "),
            "correo":input("Ingrese el nombre del integrante: "),
            "contrsaña":input("Ingrese el nombre del integrante: ")

        } 
        integrantes.append(integrante)
    return integrantes

#funcion para evaluar un grupo

def evaluarGrupo(integrantes, notasEficiencia, notasEstabilidad, notasModelo):
    promedioEficiencia = sum(notasEficiencia)/len(notasEficiencia)
    promedioEstabilidad = sum(notasEstabilidad)/len(notasEstabilidad)
    promedioModelo = sum(notasModelo)/len(notasModelo)

    notaFinal = 0.8*promedioEstabilidad + 0.1*promedioEficiencia + 0.1*promedioModelo
    return notaFinal