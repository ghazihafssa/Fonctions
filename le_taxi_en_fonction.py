def prix_course(compteur , heure):
    if compteur < 0 or heure < 0 or heure > 23:
     return ("erreur")
    elif heure >= 20 or heure < 6:
  #  prix_a_payer = prix_compteur * 1.5
     return   prix_course 
    else:
     prix_course = compteur
    return  prix_course
    return compteur , heure * 1.5

assert prix_course(10,9) ==  9
assert prix_course(10,8) == 10
assert prix_course(10,22) == 10

