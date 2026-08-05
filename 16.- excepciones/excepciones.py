def sumar_dos():
    while True: 
        a = input("valor 1: ")
        b = input("valor 2: ")

        try: 
            resultado =  int(a) + int(b)            
        except:
            print(" error ")
        else:
            break
    return resultado


print(sumar_dos())