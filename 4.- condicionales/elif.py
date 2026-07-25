ingreso = 11000
gasto = 800


if ingreso > 10000:
    
    if ingreso - gasto < 0:
        print("Estas gastando mas de lo que ganas")
    
    elif ingreso - gasto > 3000:
        print("estas muy bien economicamente")
    
    else:
        print("estas gastando demasiado")
        
elif ingreso > 1000:
    print("estas estable")
    
else:
    print("tienes problemas")