def mostrar_menu():
    print("======= Menú principal =======")
    print("1. cupos por tipo de plan")
    print("2. busqueda de planes por rango de precio")
    print("3. actualizar precio de plan")
    print("4. agregar plan")
    print("5. eliminar plan")
    print("6. salir")
    print("="*29)


def leer_opciones():
    while True:
        try:
            opcion=int(input("ingrese una opcion: "))
            if 1<=opcion<=6:
                return opcion
            else:
                print("Debe seleccionar una opción válida (1-6) ")                
        except ValueError:
            print("ERROR la opcion debe ser ingresada de forma numerica intentelo nuevamente. ")                

def validar_no_vacio(texto):
    if texto is none or texto.strip()=="":
        return False
    return True

def validar_mayor_cero(valor):
    if valor>0:
        return True
    return False                    

def validar_mayor_igual_cero(valor):
    if valor>=0:
        return True
    return False

def buscar_codigo(codigo, diccionario):
    if codigo.upper() in diccionario:
        return True
    return False

def cupos_tipo(criterio,planes,inscripciones):
    total=0
    for codigo, planes in planes.items():
        if planes[1].lower()==criterio.strip().lower():
            if codigo in inscripciones:
                total+=inscripciones[codigo][1]
    print(f"el total de inscripciones es: {total}")                

def busqueda_precio(p_min, p_max,planes,inscripciones):
    resultado=[]
    for codigo,precio in inscripciones.items():
        valor_evaluar=precio[0]
        if p_min<=valor_evaluar<=p_max:
            if codigo in planes:
                nombre_plan=planes[codigo][0]
                resultado.append(f"{nombre_plan}--{codigo}")
    resultado.sort()
    if not resultado:
        print("no se encontro ningun plan en ese rango de precios.")
    else:
        print(f"los planes encontrados son{resultado}")        

def actualizar_precio(codigo, nuevo_precio, planes):
    if not buscar_codigo(codigo,planes):
        return False
    planes[codigo.upper()][0]=nuevo_precio
    return True

def agregar_plan(codigo,nombre_plan,tipo,duracion_meses,acceso_piscina,inluye_clases,horario,precio,cupos,planes,inscripciones):
    cod_upper=codigo.upper()
    if cod_upper in planes:
        return False
    planes[cod_upper]=[nombre_plan,tipo,duracion_meses,acceso_piscina,inluye_clases,horario]
    inscripciones[cod_upper]=[precio,cupos]        
    return True

def eliminar_plan(codigo,planes,inscripciones):
    cod_upper=codigo.upper()
    if not buscar_codigo(codigo,planes):
        return False
    del planes[cod_upper]
    del inscripciones[cod_upper]        
    return True


def main():
    planes = {
        'F001': ['Plan Básico', 'mensual', 1, False, False, 'libre'],
        'F002': ['Plan Full', 'mensual', 1, True, True, 'libre'],
        'F003': ['Plan Estudiante', 'trimestral', 3, False, True,'tarde'],
        'F004': ['Plan Senior', 'trimestral', 3, True, False, 'mañana'],
        'F005': ['Plan Anual Pro', 'anual', 12, True, True, 'libre'],
        'F006': ['Plan Nocturno', 'mensual', 1, False, True, 'noche'],
        }

    inscripciones = {
        'F001': [14990, 30],
        'F002': [22990, 10],
        'F003': [39990, 0],
        'F004': [35990, 6],
        'F005': [159990, 2],
        'F006': [18990, 15],
        }        

    continuar=True
    while continuar:
        mostrar_menu()
        opcion=leer_opciones()

        if opcion==1:
            criterio= input("ingrese el tipo de plan a consultar: ").strip().lower()     
            cupos_tipo(criterio,planes,inscripciones)
            
        elif opcion ==2:
            while True:
                try:
                    p_min=int(input("ingrese precio mínimo: "))
                    p_max=int(input("ingrese precio máximo: "))
                    if p_min>=0 and p_max>=0 and p_min<=p_max:
                        break
                    else:
                        print("el valor ingresado no es valido.")
                except ValueError:
                    print("debe ingresar valores enteros")                    
            busqueda_precio(p_min,p_max,planes,inscripciones)                
        elif opcion==3:
            repetir="s"
            while repetir.lower()=="s":
                codigo=input("ingrese el codigo del plan: ")
                try:
                    nuevo_precio=int(input("ingrese nuevo precio: "))
                except ValueError:
                    print("el precio debe ser entero y debe ser mayor que 0.")                
                else:
                    exito=actualizar_precio(codigo,nuevo_precio,inscripciones)
                    if exito:
                        print("el precio se a actualizado correctamente.")
                    else:
                        print("el codigo ingresado no existe intentelo nuevamente.")                    
                repetir=input("desea actualizar otro pecio? (s/n): ")
        elif opcion==4:
            codigo=input("ingrese el codigo del nuevo plan: ")            
            nombre_plan=input("ingrese el nombre del plan: ")
            tipo=input("ingrese el tipo de plan(mensual/trimestral/anual): ")
            try:
                duracion_meses=int(input("ingrese el numero de meses que va a durar: "))
            except ValueError:
                print("debe ser un numero entero mayor a cero. intentalo nuevamente") 
            acceso_piscina=input("incluye acceso a piscina? (s/n): ")
            inluye_clases=input("incluye clases grupales?(s/n): ")
            horario=input("ingrese horario: ")
            try:
                 precio=int(input("ingrese precio del plan: "))
            except ValueError:
                print("debe ser en numero entero")       
            cupos=input("ingrese cupos:")     
        elif opcion==5:
            codigo=input("ingrese el codigo que desea eliminar: ")
            exito=eliminar_plan(codigo,planes,inscripciones)
            if exito:
                print("plan eliminado correctamente")
            else:
                print("codigo del plan no encontrado.")                
        elif opcion==6:
            print("programa finalizado.")            
            break

                     
main()
