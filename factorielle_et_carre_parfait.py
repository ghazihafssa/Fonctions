def factorielle(n):
    result = 1
    for i in range(1, n+1):
     result = result * i
    return  result 
print(factorielle(5))    

def est_carre_parfait(nombre):
    for i in range ( 0 , nombre +1):
        if i * i == nombre:
            return True
    return False
print(est_carre_parfait(49)) 
print (est_carre_parfait(50))