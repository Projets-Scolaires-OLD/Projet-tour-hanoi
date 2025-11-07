from turtle import *
from time import time
#pour sauvegarder les score
import csv
#pour vérifier s'il existe déja une sauvegarde
import os

##Partie A
def init(n):
    return [[i for i in range(n,0,-1)],[],[]]

def nbDisques(plateau, numtour):
    return len(plateau[numtour-1])

def disqueSup(plateau, numtour):
    if nbDisques(plateau, numtour) == 0:
        return 3945
    return plateau[numtour-1][-1]

def posDisque(plateau, numdisque):
    for i in range(3):
        if numdisque in plateau[i]:
            return i+1

def verifDepl(plateau, nt1, nt2):
    return nbDisques(plateau, nt1) != 0 and disqueSup(plateau, nt2) > disqueSup(plateau, nt1)

def verifVictoire(plateau, n):
    return plateau == [[],[],[i for i in range(n,0,-1)]]



##Partie C
def lireCoords(plateau):
    valable = False
    while not valable:
        tour_d =input("Tour de départ? ")
        #on vérifie qu'il a bien rentré un nombre
        nombre = len(tour_d) > 0
        for car in tour_d:
            if car  not in "0123456789-":
                nombre = False
        if not nombre:
            tour_d = 1418
        else:
            tour_d = int(tour_d)
        #s'il n'a pas rentré de nombre
        if tour_d == 1418:
            print('Veuillez entrez un nombre.')
        #s'il veut la solution
        elif tour_d == 666:
            if input('êtes vous sur de vouloir la solution? o/n ') == 'o':
                valable = True
                tour_g = 666
        #s'il veut abandonner
        elif tour_d == 3945:
            if input('êtes vous sur de vouloir quitter? o/n ') == 'o':
                valable = True
        #s'il veut annuler un coup
        elif tour_d == -1:
            if input('êtes vous sur de vouloir annulez un coup? o/n ') == 'o':
                valable = True
        #si la tour n'existe pas
        elif tour_d < 1 or tour_d > 3:
            print('Tour inexistante.')
        #si la tour est vide
        elif nbDisques(plateau,tour_d) == 0:
            print('Tour vide.')
        else:
            valable = True

    if tour_d == -1:
        tour_g = -1
    elif tour_d == 3945:
        tour_g = 3945
    elif tour_d == 666:
        tour_g = 666
    else:
        valable = False
        while not valable :
            tour_g = input("Tour de d'arriver? ")
            #on vérifie qu'il a bien rentré un nombre
            nombre = len(tour_g) > 0
            for car in tour_g:
                if car  not in "0123456789-":
                    nombre = False
            if not nombre:
                tour_g = 1418
            else:
                tour_g = int(tour_g)
            #s'il n'a pas rentré de nombre
            if tour_d == 1418:
                print('Veuillez entrez un nombre.')
            #s'il veut la solution
            elif tour_g == 666:
                if input('êtes vous sur de vouloir la solution? o/n ') == 'o':
                    valable = True
                    tour_d = 666
            #s'il veut abandonner
            elif tour_g == 3945:
                if input('êtes vous sur de vouloir quitter? o/n ') == 'o':
                    valable = True
                    tour_d = 3945
            #s'il veut redéfinir la tour de départ
            elif tour_g == -1:
                tour_d, tour_g = lireCoords(plateau)
            #si la tour n'existe pas
            elif tour_g < 1 or tour_g > 3:
                print('Tour inexistante.')
            #si c'est la tour de départ
            elif tour_g == tour_d:
                print('Tour déja séléctionnée comme tour de départ.')
            # si le déplacement est incorrect
            elif not verifDepl(plateau,tour_d,tour_g):
                    print('Déplacement impossible.')
            else:
                valable = True
    return tour_d,tour_g

def jouerUnCoup(plateau,n,liste_couleurs,dico_coups):
    move = lireCoords(plateau)
    # si le joueur n'abandonne pas
    if move[0] == -1:
        annulerDernierCoup(plateau,n,liste_couleurs,dico_coups)
    elif move[0] == 666:
        afficheSolution(plateau,n,liste_couleurs)
    elif move[0] != 3945:
        disque = disqueSup(plateau,move[0])
        print('Disque',disque,'déplacé depuis tour',move[0],'vers tour',move[1])
        # on change le disque de tour.
        effaceDisque(disque,plateau,n)
        plateau[move[0]-1].pop()
        plateau[move[1]-1].append(disque)
        dessineDisque(disque,plateau,n,liste_couleurs)
    return move

def boucleJeu(plateau,n,liste_couleurs,d):
    dico_coups = {0:(None,None)}
    victoire = False
    arret = False
    nb_coups = 0
    nb_coups_max = [float('inf'),2*(2**n-1),2**n+-1+n,2**n-1]
    max_coups = nb_coups_max[d]
    while nb_coups < max_coups and not arret and not verifVictoire(plateau,n):
        afficheCoupsTurtle(nb_coups,max_coups)
        nb_coups+=1
        update()
        move = jouerUnCoup(plateau,n,liste_couleurs,dico_coups)
        update()
        # si le joueur souhaite abandonner
        if move[0] == 3945:
            arret = True
        #si le joueur veut la solution
        elif move[0] == 666:
            nb_coups -= 1
        #si le joueur annule un coup
        elif move[0] == -1 and len(dico_coups) > 1:
            dico_coups.pop(len(dico_coups)-1)
            nb_coups -= 2
        elif move[0] == -1:
            nb_coups -= 1
        else:
            dico_coups[nb_coups] = move
    if nb_coups < max_coups and verifVictoire(plateau,n):
        victoire = True
    return nb_coups,victoire

##Partie D
def dernierCoup(dico_coups):
    return dico_coups[len(dico_coups)-1]

def annulerDernierCoup(plateau,n,liste_couleurs,dico_coups):
    if len(dico_coups) > 1:
        move = dernierCoup(dico_coups)
        disque = disqueSup(plateau,move[1])
        effaceDisque(disque,plateau,n)
        plateau[move[1]-1].pop()
        plateau[move[0]-1].append(disque)
        dessineDisque(disque,plateau,n,liste_couleurs)
    else:
        print("Pas de coups à annuler")

##Partie E
def saveDict(scores):
    with open("Scores.csv", 'w', newline='') as fichier_csv:
        writer = csv.writer(fichier_csv)
        for score in scores.values():
            writer.writerow(score)

def loadDict():
    scores = {}
    with open("Scores.csv", 'r', newline='') as fichier_csv:
        reader = csv.reader(fichier_csv)
        indice = 0
        for ligne in reader:
            #on transforme les nombres de str à int ou float
            list = [ligne[0]]
            list.append(int(ligne[1]))
            list.append(int(ligne[2]))
            list.append(float(ligne[3]))
            scores[indice] = list
            indice += 1
    return scores

def addScore(scores,nom,n,nb_coups,t):
    scores[len(scores)] = (nom,n,nb_coups,t)

def afficheScores(scores,n=3945):
    #on récupère les scores
    scores = list(scores.values())
    if n!= 3945:
        tmp = []
        for score in scores:
            if score[1] == n:
                tmp.append(score)
        scores = score
    #on tri les scores
    scores.sort(key=lambda x: x[2])
    #on les affiches
    for score in scores:
        print("Nom :",score[0]," Nombre de coups :",score[2]," Temps (en s) :",score[3],end="")
        if n == 3945:
            print("  Nombre de disques :",score[1],end="")
        print()

def afficheChronos(scores,n=3945):
    #on récupère les scores
    scores = list(scores.values())
    if n!= 3945:
        tmp = []
        for score in scores:
            if score[1] == n:
                tmp.append(score)
        scores = score
    #on tri les scores
    scores.sort(key=lambda x: x[3])
    #on les affiches
    for score in scores:
        print("Nom :",score[0]," Nombre de coups :",score[2]," Temps (en s) :",score[3],end="")
        if n == 3945:
            print("  Nombre de disques :",score[1],end="")
        print()

def reflexionMoy(scores):
    #on récupère le nombre de coups total et le temps total de chaque joueur
    joueurs = {}
    for score in scores.values():
        if score[0] not in joueurs:
            joueurs[score[0]] = [score[3],score[2]]
        else:
            joueurs[score[0]][0] += score[3]
            joueurs[score[0]][1] += score[2]
    #on calcule la moyenne pour chaque joueur
    for joueur in joueurs:
        joueurs[joueur] = joueurs[joueur][0] / joueurs[joueur][1]
    return joueurs

def joueurRapides(scores):
    joueurs = list(reflexionMoy(scores).items())
    joueurs.sort(key=lambda x: x[2])
    for joueur in joueurs:
        print("Nom :",joueur[0]," Temps par coups moyens :",joueur[1])

##Partie F
def solution(n, depart=1, intermediaire=2, arrivee=3):
    if n == 1:
        return (depart,arrivee)
    elif n == 2:
        rep = []
        rep.append(solution(n-1, depart, arrivee, intermediaire))
        rep.append((depart,arrivee))
        rep.append(solution(n-1, intermediaire, depart, arrivee))
        return rep
    else:
        rep = []
        rep.extend(solution(n-1, depart, arrivee, intermediaire))
        rep.append((depart,arrivee))
        rep.extend(solution(n-1, intermediaire, depart, arrivee))
        return rep

def afficheSolution(plateau,n,liste_couleurs):
    save = plateau
    plateau = init(n)
    dessineConfig(plateau,n,liste_couleurs)
    soluce = solution(n)
    for move in soluce:
        disque = disqueSup(plateau,move[0])
        print('Disque',disque,':',move[0],'→',move[1])
        effaceDisque(disque,plateau,n)
        plateau[move[0]-1].pop()
        plateau[move[1]-1].append(disque)
        dessineDisque(disque,plateau,n,liste_couleurs)
    effaceConfig(plateau,n)
    dessineConfig(save,n,liste_couleurs)

###Jeu
def Jeu(scores={}):
    n = int(numinput('configuration','Nombre de disques : ',minval=1,maxval=6))
    p = int(numinput('configuration','Nombre de coups limités (1=oui, 0=non) : ',minval=0,maxval=1))
    d = 0
    if p == 1:
        d = int(numinput('configuration','Difficulté, de 1 à 3 (influe sur le nombre de coups) : ',minval=1,maxval=3))
    couleurs = ["#FFCB60","#FFB74D","#FF9933","#FF801A","#FF6600","#FF4D00"]
    plateau = init(n)
    title("Tour de Hanoï")
    speed(0)
    hideturtle()
    dessinePlateau(n)
    dessineConfig(plateau,n,couleurs)
    update()
    t0 = time()
    nb_coups, victoire = boucleJeu(plateau,n,couleurs,d)
    t = time() - t0
    if victoire:
        nom = textinput("Victoire","Nom du joueur")
        addScore(scores,nom,n,nb_coups,t)
    endScreen(scores,victoire)

def Main():
    #initialisation de la fenêtre turtle
    title("Tour de Hanoï")
    screensize(400,300)
    speed(0)
    hideturtle()
    colormode(255)
    #si le fichier Score.csv n'existe pas
    if not os.path.isfile("Score.csv"):
        saveDict({})
    scores = loadDict()
    dessinerMenu(scores)





###Partie graphique
## Affichage du jeu
def dessinePlateau(n):
    clear()
    base = (40+30*n)*3
    hauteur_tour = 21*(n+1)
    up()
    goto(-base//2,-hauteur_tour//2)
    down()
    #on dessine la base
    for _ in range(2):
        forward(base)
        right(90)
        forward(20)
        right(90)
    #on dessine les tours
    for _ in range(3):
        forward((base/6)-3)
        left(90)
        forward(hauteur_tour)
        right(90)
        forward(6)
        right(90)
        forward(hauteur_tour)
        left(90)
        forward((base/6)-3)
    #affichage de la phrase en bas de l'écran
    up()
    goto(-372,-278)
    fillcolor('black')
    down()
    write('Pour voir la solution, taper 666 comme tour.',font=('Arial',10,'normal'))
    up()
    right(90)
    forward(12)
    left(90)
    down()
    write('Pour abandonner, taper 3945 comme tour.',font=('Arial',10,'normal'))
    up()
    right(90)
    forward(12)
    left(90)
    down()
    write('Pour annuler un coup, taper -1 comme tour de départ.',font=('Arial',10,'normal'))
    up()
    right(90)
    forward(12)
    left(90)
    down()
    write("Pour redéfinir la tour de départ, taper -1 comme tour d'arrivé.",font=('Arial',10,'normal'))


def dessineDisque(nd, plateau, n, liste_couleurs=["#FF0000"]):
    base = (40+30*n)*3
    hauteur_tour = 21*(n+1)
    taille = (40+30*(nd-1))/2
    up()
    #on se place 1 pixel plus haut pour eviter d'affecter ce qui se trouve en dessous du disque
    goto(-base//2,-hauteur_tour//2+1)
    #on determine la tour du disque nd
    numtour = posDisque(plateau,nd)
    #on se place sur la première tour
    forward((base/6))
    #on avance selon la tour visée
    for _ in range(numtour-1):
        forward(base/3)
    #si notre disque se retrouve au dessus d'autres disque alors on monte
    if nbDisques(plateau,numtour) > 1 and plateau[numtour-1][0] != nd:
        i = 0
        left(90)
        while i < nbDisques(plateau,numtour) and plateau[numtour-1][i] != nd:
            forward(21)
            i+=1
        right(90)
    down()
    #on dessine le disque.
    color(liste_couleurs[(nd-1)%len(liste_couleurs)])
    fillcolor(liste_couleurs[(nd-1)])
    begin_fill()
    for _ in range(2):
        forward(taille)
        left(90)
        forward(20)
        left(90)
        forward(taille)
    end_fill()
    fillcolor('black')
    color('black')

def effaceDisque(nd, plateau, n):
    base = (40+30*n)*3
    hauteur_tour = 21*(n+1)
    taille = (40+30*(nd-1))/2
    up()
    #on se place 1 pixel plus haut pour eviter d'affecter ce qui se trouve en dessous du disque
    goto(-base//2,-hauteur_tour//2+1)
    #on determine la tour du disque nd
    numtour = posDisque(plateau,nd)
    #on se place sur la première tour
    forward((base/6))
    #on avance selon la tour visée
    for _ in range(numtour-1):
        forward(base/3)
    #si notre disque se retrouve au dessus d'autres disque alors on monte
    if nbDisques(plateau,numtour) > 1 and plateau[numtour-1][0] != nd:
        i = 0
        left(90)
        while i < nbDisques(plateau,numtour) and plateau[numtour-1][i] != nd:
            forward(21)
            i+=1
        right(90)
    down()
    #on efface le disque
    fillcolor('white')
    color('white')
    begin_fill()
    for _ in range(2):
        forward(taille)
        left(90)
        forward(20)
        left(90)
        forward(taille)
    end_fill()
    fillcolor('black')
    color('black')
    # on reconstruit la tour.
    for i in range(2):
        up()
        forward(3)
        left(90)
        forward(i)
        down()
        forward(21)
        up()
        left(90)
        forward(3)
        down()

def dessineConfig(plateau, n, liste_couleurs):
    #on dessine tout les disques
    for nd in range(1,n+1):
        dessineDisque(nd, plateau, n, liste_couleurs)

def effaceConfig(plateau, n):
    #on efface tout les disques
    for nd in range(1,n+1):
        effaceDisque(nd, plateau, n)

def afficheCoupsTurtle(nb_coups,max_coups):
    up()
    goto(-372,302)
    #on efface le nombre de coup
    fillcolor('white')
    begin_fill()
    for _ in range(2):
        forward(100)
        left(90)
        forward(100)
        left(90)
        forward(100)
    end_fill()
    fillcolor('black')
    down()
    #on écrit le nouveau nombre de coup
    write('Coups : '+str(nb_coups),font=('Arial',10,'normal'))
    if max_coups != float('inf'):
        up()
        right(90)
        forward(12)
        left(90)
        down()
        write('Coup max : '+str(max_coups),font=('Arial',10,'normal'))

## Affichage du menu
def actionMenu(x, y, scores):
    if -75 <= x <= 75 and 10 <= y <= 46:
        Jeu(scores)
    if -75 <= x <= 75 and-40 <= y <= -4:
        dessinerScore(scores)
    if -75 <= x <= 75 and -90 <= y <= -54:
        saveDict(scores)
        bye()

def actionEnd(x, y, scores):
    if -75 <= x <= 75 and -130 <= y <= -94:
        dessinerMenu(scores)

def actionScore(x, y, scores):
    if -75 <= x <= 75 and 4 <= y <= 40:
        Highscore(scores)
    if -75 <= x <= 75 and -40 <= y <= -4:
        dessinerMenu(scores)

def dessinerBouton(x, y, texte):
    up()
    goto(x, y)
    fillcolor((222,222,222))
    begin_fill()
    down()
    goto(x + 150, y)
    goto(x + 150, y + 36)
    goto(x, y + 36)
    goto(x, y)
    up()
    end_fill()
    goto(x + 75, y + 18)
    write(texte, align="center", font=("Arial", 12, "normal"))

def Highscore(scores):
    m = int(numinput("Highscore","Trier par : 1=temps  2=coups  3=temps moyen",minval=1,maxval=3))
    if m == 1:
        n = int(numinput("Highscore","Pour combien de disques (0=tous)",minval=0,maxval=6))
        if n == 0:
            n=3945
        afficheChronos(scores,n)
    elif m == 2:
        n = int(numinput("Highscore","Pour combien de disques (0=tous)",minval=0,maxval=6))
        if n == 0:
            n=3945
        afficheScores(scores,n=3945)
    else:
        joueurRapides(scores)
    dessinerScore(scores)


def dessinerScore(scores):
    clear()
    #dessiner les boutons
    dessinerBouton(-75, 4, "Meilleur")
    dessinerBouton(-75, -40, "Retour")
    #maintenir la fenêtre ouverte
    listen()
    onscreenclick(lambda x, y: actionScore(x, y, scores))
    mainloop()

def dessinerMenu(scores):
    clear()
    up()
    goto(0,75)
    down()
    write('Tour de Hanoï',align="center",font=('Arial',30,'bold'))
    #dessiner les boutons
    dessinerBouton(-75, 10, "Jouer")
    dessinerBouton(-75, -40, "Scores")
    dessinerBouton(-75, -90, "Quitter")
    #maintenir la fenêtre ouverte
    listen()
    onscreenclick(lambda x, y: actionMenu(x, y, scores))
    mainloop()

def endScreen(scores,victoire):
    up()
    goto(0,75)
    down()
    if victoire:
        write('Gagné',align="center",font=('Arial',30,'bold'))
    else:
        write('Perdu',align="center",font=('Arial',30,'bold'))
    dessinerBouton(-75, -130, "Menu Principal")
    listen()
    onscreenclick(lambda x, y: actionEnd(x, y, scores))
    mainloop()















if __name__ == "__main__":
    Main()