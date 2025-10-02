"""
Le programme encode une chaine de caractères par une liste de tuples. 
Chaque tuple est composé d’un caractère (et d’un seul) 
et du nombre d’occurences consécutives de ce caractère.
"""
#### Imports et définition des variables globales

# Mandatory for the recursive solution to work on large inputs
import sys
sys.setrecursionlimit(2000)


#### Fonctions secondaires


def artcode_i(s):
    """
    retourne la liste de tuples encodant une chaîne de caractères passée en argument 
    selon un algorithme itératif

    Args:
        s (str): la chaîne de caractères à encoder

    Returns:
        list: la liste des tuples (caractère, nombre d'occurences)
    """
    #### Méthode personnelle ####

    lettre_actuelle = s[0]
    encodage = [(lettre_actuelle,1)]

    for c in s[1:]:
        if c == lettre_actuelle:
            encodage[-1] = (c, encodage[-1][1] + 1)
        else:
            encodage.append((c,1))
            lettre_actuelle = c

    #############################

    #### Méthode proposée par l'énoncé ####

    #c = [s[0]]
    #o = [1]
    #for k in range(1, len(s)):
    #    if s[k] == s[k-1]:
    #        o[-1] += 1
    #    else:
    #
    #        c.append(s[k])
    #        o.append(1)
    #encodage = [e for e in zip(c,o)]

    #######################################
    return encodage


def artcode_r(s):
    """
    retourne la liste de tuples encodant une chaîne de caractères passée en argument 
    selon un algorithme récursif

    Args:
        s (str): la chaîne de caractères à encoder

    Returns:
        list: la liste des tuples (caractère, nombre d'occurences)
    """
    if s == "":
        return []

    k = 1
    first = s[0]
    for c in s[1:]:
        if c == first:
            k += 1
        else:
            break
    return [(first, k)] + artcode_r(s[k:])

#### Fonction principale


def main():
    """
    Fonction principale utilisée pour vérifier le bon fonctionnement des fonctions secondaires.
    """
    print(artcode_i('MMMMaaacXolloMM'))
    print(artcode_r('MMMMaaacXolloMM'))

if __name__ == "__main__":
    main()
