#Dans le deuxième exemple, pourquoi a vaut None ?
#  Explique-le avec tes mots.
#Car y 'a pas de return , et fonction sans return => None
#Change un assert pour qu’il soit faux, lance le programme et lis le message en partant de la dernière ligne.
AssertionError
#Exercices guidés
def mention(note):
    if note<10 :
        return("Non admis")
    elif note<12:
        return("Passable") 
    elif note < 14 :
        return("A.bien")     
    elif note < 16 :
        return("Bien")
    else :
       return("Tres bien")
print(mention(15))                       