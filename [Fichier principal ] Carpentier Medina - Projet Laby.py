#CARPENTIER RODRIGUE
#MEDINA PIERRE


#Importation des modules :
#Turtle et tt (raccourcis de turtle) pour l'affichage graphique
#Copy pour les copy en profondeur de listes
#Floor pour les calculs de parties entières
#Time pour les mesures de temps d'exploration

import turtle
import turtle as tt
import copy
from math import floor
import time


#PARTIE 1:
#
#Dans cette partie :
#
#Récupération du nom du labyrinthe par le joueur. On l'affiche textuellement dans la console
#Le joueur peut décider de toutes les variables du labyrinthe. Toutes ces caractéristiques sont stockées dans un dictionnaire
#Affichage du labyrinthe graphiquement dans turtle. On affiche les murs, l'entrée, la sortie, les impasses et les carrefours de couleurs différentes
#Création d'outils de conversion : de pixel vers cellule et de cellule vers pixel. On s'assure aussi de pouvoir vérifier si un clic est bien dans le labyrinthe
#Création d'un outil de mesure de type de Cellule : Cela nous permet de connaître le type d'une cellule avec ses coordonnées de lignes et colonnes

def labyFromFile(fn):
    """Prends en argument le nom d'un fichier existant. Extrait de ce fichier les coordonnées d'entrée, de sortie sous forme de listes.
    Extrait du fichier le labyrinthe, qu'elle renvoie sous la forme d'une liste de liste (0 pour les passages, 1 pour les murs).
    Retourne les listes d'entrée, de sortie, et de labyrinthe"""
    f = open(fn)
    laby = []                                           #Ouverture du fichier
    indline = 0                                     
    for fileline in f:
        labyline = []
        inditem = 0
        for item in fileline:                           #Conversion des ".,#,x,X" en 0 et 1 dans une liste de liste
            if item == ".":                             #Les coordonnées de l'entrée (x) et de la sortie (X) sont conservés en mémoire
                labyline.append(0)
            elif item == "#":
                labyline.append(1)
            elif item == "x":
                labyline.append(0)
                mazeIn = [indline, inditem]
            elif item == "X":
                labyline.append(0)
                mazeOut = [indline, inditem]
            inditem += 1
        laby.append(labyline)
        indline += 1
    f.close()
    return laby, mazeIn, mazeOut                        #Retour des listes d'entrées, de sortie, et de la liste de liste de structure du labyrinthe

def afficheTextuel(fichier, dicoJeu):
    """ Prends en argument des listes de 0 et de 1 correspondant à un labyrinthe. Affiche textuellement dans la console
    le labyrinthe, avec les murs sous forme de #, l'entrée sous la forme d'un X et la sortie sous la forme d'un O.
    Garde en mémoire dans un dictionnaire passé en argument les coordonnées de l'entrée et de la sortie."""
    labyrinthe=list(fichier)
    dicoJeu["Laby"]=labyrinthe[0]                       #Sauvegarde de la structure de notre labyrinthe dans notre dictionnaire dicoJeu
    matrice=copy.deepcopy(labyrinthe)                   #Copie en profondeur de la liste du fichier passé en argument, puisque l'on va modifier cette liste
    entree=matrice[1]
    sortie=matrice[2]
    laby=matrice[0]
    j=0
    print("Affichage dans la console de notre labyrinthe : ", end="\n")
    for elem in laby:
        i=0
        while i<len(elem):
            if i==entree[1] and j==entree[0]:           #Conversion de notre liste au format '#'. On modifie donc la copie en profondeur de notre liste
                elem[i]="X"
            elif i==sortie[1] and j==sortie[0]:
                elem[i]="O"
            if elem[i]==1:
                elem[i]="#"
            elif elem[i]==0:
                elem[i]=" "
            i+=1
        j+=1
    for elem in laby:                                   #On print notre labyrinthe dans la console, ligne par ligne, sous format textuel
        for colonne in elem:
            print(colonne, end="")
        print()
    dicoJeu["Entrée"]=entree                            #Sauvegarde des coordonnées d'entrée et de sortie dans notre dictionnaire dicoJeu
    dicoJeu["Sortie"]=sortie
    print()
    print("Dictionnaire associé:",dicoJeu)
    print()
    return dicoJeu                                      #Retour du dicoJeu modifié 

    

def remplissage(n):
    """Crée un carré de taille n par n et le remplis d'une couleur unie."""
    turtle.speed(0)                                     #Vitesse maximale pour le tracage du carré
    turtle.begin_fill()                                 #Début de définition de la zone à remplir
    for i in range(0, 4):
        turtle.forward(n)
        turtle.right(90)
    turtle.forward(n)
    turtle.end_fill()                                   #Fin de définition de la zone à remplir 
    
def typeCellule(ligne, colonne, dicoJeu):
    """Prends en argument les coordonnés ligne et colonne d'une celulle et renvoie le type de cette cellule dans le labyrinthe.
    Ici les différents types sont Entrée, Sortie, Mur, Passage Standard, Carrefour & Impasse."""
    laby=dicoJeu["Laby"]
    entree=dicoJeu["Entrée"]                            #Récupération de l'entrée, de la sortie, et de la structure du labyrinthe via le dicoJeu passé en argument 
    sortie=dicoJeu["Sortie"]
    if ligne==entree[0]and colonne==entree[1]:          #Retour de l'entrée ou de la sortie si les coordonnées passées en argument correspondent aux coordonnées d'entrée ou de sortie
        return "Entrée"
    elif ligne==sortie[0]and colonne==sortie[1]:
        return "Sortie"
    (ligne_max,colonne_max)=taille_laby(dicoJeu)                                #Récupération de la taille du labyrinthe via la fonction taille_laby
    if ligne>=ligne_max or colonne>=colonne_max or ligne<0 or colonne<0:        #Vérification si les coordonnées i et j sont bien présentes dans le labyrinthe, et non en dehors
        return "Mur"
    id_ligne=0
    cpt_passage=0
    while id_ligne<len(laby):                                                   #Compteur de passages possibles, en regardant pour la cellule sur laquelle on travaille si l'élement
        id_colonne=0                                                            #a sa droite, a sa gauche, en haut, et en bas, est un 0. 
        while id_colonne<len(laby[id_ligne]):                                   
            if id_ligne==ligne and id_colonne==colonne:
                liste_ligne=laby[id_ligne]
                elem=liste_ligne[id_colonne]
                if elem==0:
                    if liste_ligne[id_colonne+1]==0:
                        cpt_passage+=1
                    if liste_ligne[id_colonne-1]==0:
                        cpt_passage+=1
                    if (id_ligne-1)>=0:
                        ligne_inf=laby[id_ligne-1]
                        if ligne_inf[id_colonne]==0:
                            cpt_passage+=1
                    if (id_ligne+1)<=len(laby):
                        ligne_sup=laby[id_ligne+1]
                        if ligne_sup[id_colonne]==0:
                            cpt_passage+=1
                else:
                    return "Mur"
            id_colonne+=1
        id_ligne+=1
    if cpt_passage==1:                                                          #Retour du type de la cellule en fonction du nombre de passages qui l'entourent. Un pour l'impasse,
        return("Impasse")                                                       #Deux pour un passage standard, Trois ou plus pour un carrefour. 
    elif cpt_passage==2:
        return("Passage standard")
    else:
        return("Carrefour")

def afficheGraphique(labyrinthe, dicoJeu):
    """Demande au joueur les coordonnées de départ, puis l'épaisseur des murs.
    Dessine le labyrinthe (avec turtle). L'entrée, la sortie, les impasses, et les carrefours sont dessinés d'une couleur différente (respectivement rouge, vert, bleu clair, violet).
    Stocke les valeurs de (x,y) de départ et d'épaisseur dans le dictionnaire placé en argument. """
    turtle.tracer(0)
    a=int(input("Coordonée x (abscisse) de départ pour le dessin du labyrinthe : "))
    b=int(input("Coordonée y (ordonnée) de départ pour le dessin du labyrinthe : "))                                                            #Récupération via le joueur des coo de
    n=int(input("Epaisseur des murs : "))                                                                                                       #départ et de l'épaisseur des murs
    print()
    print("Code couleur :","Entrée = Rouge", "Sortie = Vert", "Carrefours = Violet", "Impasses = Bleu Clair", "Murs = Noirs", sep="\n")         #Explication du code couleur
    laby=list(labyrinthe)
    turtle.up()
    turtle.goto(a,b)                                                                                                                            #Positionnement de la tortue à l'entrée
    turtle.down()
    turtle.speed(0)
    entree=laby[1]
    sortie=laby[2]
    ligne=0
    id_ligne=0
    i=1
    for elem in laby[0]:                                                        #Remplissage de chaque "case" du labyrinthe suivant son type.
        colonne=0                                                               #Pour connaitre le type de la case, on fait appel à la fonction typeCellule
        for coord in elem:                                                      #Pour remplir la case rapidement, on fait appel à la fonction remplissage
            id_colonne=0
            if colonne==entree[1] and ligne==entree[0]:
                turtle.fillcolor("red")
                remplissage(n)
                turtle.fillcolor("black")
            elif colonne==sortie[1] and ligne==sortie[0]:
                turtle.fillcolor("green")
                remplissage(n)
                turtle.fillcolor("black")
            elif coord==1:
                 remplissage(n)
            elif coord==0:
                if typeCellule(ligne,colonne,dicoJeu)=="Carrefour":
                    turtle.fillcolor("purple")
                    remplissage(n)
                    turtle.fillcolor("black")
                elif typeCellule(ligne,colonne,dicoJeu)=="Impasse":
                    turtle.fillcolor("lightblue")
                    remplissage(n)
                    turtle.fillcolor("black")
                else:
                    turtle.up()
                    turtle.forward(n)
                    turtle.down()
            colonne+=1
        ligne+=1       
        turtle.up()
        turtle.goto(a,b-(n*i))
        turtle.down()
        i+=1
    turtle.tracer(1)
    dicoJeu["Coordonnees de depart"]=[a,b]                                      #Stockage dans le dicoJeu des coordonnées de départ et de l'épaisseur des murs 
    dicoJeu["Epaisseur des murs"]=n
    return dicoJeu   


def pixel2cell(x,y,dicoJeu):
    """Convertit des coordonnées x et y en coordonnées lignes et colonnes à l'intérieur du labyrinthe, en fonction des coordonnées
    de depart de dessin du labyrinthe, et de la taille de ce dernier (épaisseur des murs)."""
    epaisseur=dicoJeu['Epaisseur des murs']                                     #Récupération des coordonnées de départ et de l'épaisseur des murs dans 
    coord_depart=dicoJeu['Coordonnees de depart']                               #le dicoJeu passé en argument 
    colonne=(x-coord_depart[0])/epaisseur                                           
    ligne=(y-coord_depart[1])/epaisseur                                         #Convertit les coordonnées pixel x/y en colonnes/lignes par rapport aux coordonnées de départ, et avec un facteur épaisseur
    return (floor(abs(colonne)),floor(abs(ligne)), dicoJeu)                     #Passage à la valeur absolue pour les pixels dans des cadrans négatifs. 
                                                                                #Passage à la partie entière pour récupérer des lignes/colonnes entières, peu importe l'endroit de la case où le clic a été effectué
def taille_laby(dicoJeu):
    """Renvoie la taille du labyrinthe d'un fichier dont le nom est mis en argument (le nombre de ligne et de colonnes)."""
    laby=dicoJeu["Laby"]                                                        #Récupération de la structure du labyrinthe via le dictionnaire passé en argument
    colonne=len(laby[0])                                                        #Mesure de la taille de la première ligne pour connaitre le nombre de colonnes
    ligne=len(laby)                                                             #Mesure de la taille totale de la liste pour connaître le nombre de lignes
    return(ligne, colonne)

def testClic(x,y,dicoJeu):
    """Converti les coordonnées d'un click en pixel(utilisant la fonction pixel2cell) et vérifie si ce clic 
    appartient au Labyrinthe. Si c'est le cas, renvoie la position dans le labyrinthe. Fais appel à la fonction taille_laby et pixel2cell."""
    (colonne,ligne,dicoJeu)=pixel2cell(x,y,dicoJeu)                             #Conversion des coordonnées x/y passés en argument en colonne/ligne 
    (xmax,ymax)=taille_laby(dicoJeu)                                            #Récupération de la taille du labyrinthe, avec les valeurs maximales de ligne et colonne
    if ligne<0 or colonne<0 or ligne>xmax or colonne>ymax:                      #Vérification si le clic figure bien dans le labyrinthe
        print("Erreur ! Clic hors du labyrinthe !")
    else:
        print("Le clic se situe sur la ligne", ligne, "et sur la colonne", colonne)

def cell2pixel(i,j,dicoJeu):
    """Recoit les coordonnées i et j d'une cellule, mises en arguments, et les convertit en coordonnées x et y de pixels, par raport à la position de
    départ et la taille du labyrinthe."""
    epaisseur=dicoJeu['Epaisseur des murs']                                     #Récupération de l'épaisseur des murs via le dicoJeu
    coord_depart=dicoJeu['Coordonnees de depart']                               #Récupération des coordonnées de départ via le dicoJeu
    pixel_x=(j)*epaisseur+1/2*epaisseur
    pixel_y=-((i)*epaisseur+1/2*epaisseur)                                      #Conversion des coord lignes/colonnes en pixels, avec un facteur 1/2 en plus pour avoir les coo du centre de la cellule
    pixel_x=coord_depart[0]+pixel_x
    pixel_y=coord_depart[1]+pixel_y                                             #Ajustement des coordonnées en pixel par rapport à la position de départ du labyrinthe
    return(pixel_x, pixel_y, dicoJeu)


#PARTIE 2:
#
#Dans cette partie :
#
#Création de fonctions de déplacement selon les 4 directions.
#Le joueur peut se déplacer dans le labyrinthe. Il ne peux pas traverser les murs, et reçois un message de félicitations lorsqu'il arrive à la sortie.
#La tortue change de couleur selon la case où elle se trouve
#Création d'un outil permettant de faire suivre automatiquement à la tortue une liste de déplacement rentrée en argument. Dans les deux sens.
#


def gauche():
    """A l'aide de cell2pixel et typeCellule, cette fonction va analyser la possibilité pour la tortue de se déplacer
    à sa gauche ou non, en rencontrant des Cellules spéciales (Impasse ou carrefour par exemple) la tortue va changer de couleur.
    La fonction renverra une variable de type booleennes: False ou rien si le déplacement est possible."""
    turtle.color("black")
    copie=dicoJeu
    epaisseur=copie["Epaisseur des murs"]                                       #Récupération de l'épaisseur et des coordonnées de sortie via une copie du dicoJeu
    sortie=copie["Sortie"]
    x_coo=turtle.xcor()
    y_coo=turtle.ycor()
    (i,j,copie)=pixel2cell(x_coo,y_coo,copie)                                   #Conversion des coordonnées x et y de position de la cellule en coordonnées ligne/colonne
    if typeCellule(j,i-1,copie)=="Mur" or typeCellule(j,i-1,copie)=="Entrée":
        print("Erreur ! Vous essayer de sortir du labyrinthe !")                #Si la cellule à gauche de la tortue est un mur ou l'entrée, la tortue ne peux pas passer, rougit, et un message d'erreur s'affiche
        turtle.color("red")
        return False                                                            #La fonction retourne False si la tortue ne peux pas se déplacer à gauche
    else:
        tt.setheading(180)                                                      #Positionnement de la tortue vers la gauche
        tt.forward(epaisseur)
        liste_compteur.append("G")                                              #Déplacement de la tortue vers la gauche, et stockage du déplacement dans une liste
        x_coo=turtle.xcor()
        y_coo=turtle.ycor()
        (i,j,copie)=pixel2cell(x_coo,y_coo,copie)
        if i==sortie[1] and j==sortie[0]:
            turtle.color("green")                                               #Si la tortue est arrivée, elle verdit et un message de réussite s'affiche
            print("Bravo, tu t'es échappé !")
            print("Fermez la fenêtre pour continuer l'aventure ou appuie sur le bouton x si vous êtes en mode manuel !")
        elif typeCellule(j,i,dicoJeu)=="Impasse":
            turtle.color("blue")
        elif typeCellule(j,i,dicoJeu)=="Carrefour":                             #Selon si la tortue est dans une impasse ou un carrefour, sa couleur devient bleu ou blanche
            turtle.color("white")
    
def droite():
    """A l'aide de cell2pixel et typeCellule, cette fonction va analyser la possibilité pour la tortue de se déplacer
    à sa droite ou non, en rencontrant des Cellules spéciales (Impasse ou carrefour par exemple) la tortue va changer de couleur.
    La fonction renverra une variable de type booleennes: False ou rien si le déplacement est possible."""
    turtle.color("black")
    copie=dicoJeu
    epaisseur=copie["Epaisseur des murs"]                                       #Récupération de l'épaisseur et des coordonnées de sortie via une copie du dicoJeu
    sortie=copie["Sortie"]
    x_coo=turtle.xcor()
    y_coo=turtle.ycor()
    (i,j,copie)=pixel2cell(x_coo,y_coo,copie)                                   #Conversion des coordonnées x et y de position de la cellule en coordonnées ligne/colonne
    if typeCellule(j,i+1,copie)=="Mur" or typeCellule(j,i+1,copie)=="Entrée":
        print("Erreur ! Vous essayer de sortir du labyrinthe !")                #Si la cellule à droite de la tortue est un mur ou l'entrée, la tortue ne passe pas, rougit, et un message d'erreur s'affiche
        turtle.color("red")
        return False                                                            #La fonction retourne False si la tortue ne peux pas se déplacer à droite
    else:
        tt.setheading(0)                                                        #Positionnement de la tortue vers la droite
        tt.forward(epaisseur)
        liste_compteur.append("D")                                              #Déplacement de la tortue vers la droite, et stockage du déplacement dans une liste 
        x_coo=turtle.xcor()
        y_coo=turtle.ycor()
        (i,j,copie)=pixel2cell(x_coo,y_coo,copie)
        if i==sortie[1] and j==sortie[0]:
            turtle.color("green")
            print("Bravo, tu t'es échappé !")                                   #Si la tortue est arrivée, elle verdit et un message de réussite s'affiche
            print("Fermez la fenêtre pour continuer l'aventure ou appuie sur le bouton x si vous êtes en mode manuel !")
        elif typeCellule(j,i,dicoJeu)=="Impasse":
            turtle.color("blue")
        elif typeCellule(j,i,dicoJeu)=="Carrefour":
            turtle.color("white")                                               #Selon si la tortue est dans une impasse ou un carrefour, sa couleur devient bleu ou blanche



def bas():
    """A l'aide de cell2pixel et typeCellule, cette fonction va analyser la possibilité pour la tortue de se déplacer
    en bas d'elle-meme ou non, en rencontrant des Cellules spéciales (Impasse ou carrefour par exemple) la tortue va changer de couleur.
    La fonction renverra une variable de type booleennes: False ou rien si le déplacement est possible."""
    turtle.color("black")
    copie=dicoJeu                                                               #Récupération de l'épaisseur et des coordonnées de sortie via une copie du dicoJeu
    epaisseur=copie["Epaisseur des murs"]
    sortie=copie["Sortie"]
    x_coo=turtle.xcor()
    y_coo=turtle.ycor()
    (i,j,copie)=pixel2cell(x_coo,y_coo,copie)                                   #Conversion des coordonnées x et y de position de la cellule en coordonnées ligne/colonne
    if typeCellule(j+1,i,copie)=="Mur"or typeCellule(j+1,i,copie)=="Entrée":
        print("Erreur ! Vous essayer de sortir du labyrinthe !")                #Si la cellule en bas de la tortue est un mur ou l'entrée, la tortue ne passe pas, rougit, et un message d'erreur s'affiche
        turtle.color("red")
        return False                                                            #La fonction retourne False si la tortue ne peux pas se déplacer en bas
    else:
        tt.setheading(270)                                                      #Positionnement de la tortue vers le bas
        tt.forward(epaisseur)
        liste_compteur.append("B")                                              #Déplacement de la tortue vers le bas, et stockage du déplacement dans une liste 
        x_coo=turtle.xcor()
        y_coo=turtle.ycor()
        (i,j,copie)=pixel2cell(x_coo,y_coo,copie)
        if i==sortie[1] and j==sortie[0]:
            turtle.color("green")                                               #Si la tortue est arrivée, elle verdit et un message de réussite s'affiche
            print("Bravo, tu t'es échappé !")
            print("Fermez la fenêtre pour continuer l'aventure ou appuie sur le bouton x si vous êtes en mode manuel !")
        elif typeCellule(j,i,dicoJeu)=="Impasse":
            turtle.color("blue")
        elif typeCellule(j,i,dicoJeu)=="Carrefour":
            turtle.color("white")                                               #Selon si la tortue est dans une impasse ou un carrefour, sa couleur devient bleu ou blanche
            

def haut():
    """A l'aide de cell2pixel et typeCellule, cette fonction va analyser la possibilité pour la tortue de se déplacer
    en haut d'elle-meme ou non, en rencontrant des Cellules spéciales (Impasse ou carrefour par exemple) la tortue va changer de couleur.
    La fonction renverra une variable de type booleennes: False ou rien si le déplacement est possible."""
    turtle.color("black")
    copie=dicoJeu                                                               #Récupération de l'épaisseur et des coordonnées de sortie via une copie du dicoJeu
    epaisseur=copie["Epaisseur des murs"]
    sortie=copie["Sortie"]
    x_coo=turtle.xcor()
    y_coo=turtle.ycor()
    (i,j,copie)=pixel2cell(x_coo,y_coo,copie)                                   #Conversion des coordonnées x et y de position de la cellule en coordonnées ligne/colonne
    if typeCellule(j-1,i,copie)=="Mur" or typeCellule(j-1,i,copie)=="Entrée":
        turtle.color("red")
        print("Erreur ! Vous essayer de sortir du labyrinthe !")                #Si la cellule en haut de la tortue est un mur ou l'entrée, la tortue ne passe pas, rougit, et un message d'erreur s'affiche
        return False                                                            #La fonction retourne False si la tortue ne peux pas se déplacer en haut
    else:
        tt.setheading(90)                                                       #Positionnement de la tortue vers le haut
        tt.forward(epaisseur)
        liste_compteur.append("H")                                              #Déplacement de la tortue vers le haut, et stockage du déplacement dans une liste
        x_coo=turtle.xcor()
        y_coo=turtle.ycor()
        (i,j,copie)=pixel2cell(x_coo,y_coo,copie)
        if i==sortie[1] and j==sortie[0]: 
            turtle.color("green")                                               #Si la tortue est arrivée, elle verdit et un message de réussite s'affiche
            print("Bravo, tu t'es échappé !")
            print("Fermez la fenêtre pour continuer l'aventure ou appuie sur le bouton x si vous êtes en mode manuel !")
        elif typeCellule(j,i,dicoJeu)=="Impasse":
            turtle.color("blue")
        elif typeCellule(j,i,dicoJeu)=="Carrefour":
            turtle.color("white")                                               #Selon si la tortue est dans une impasse ou un carrefour, sa couleur devient bleu ou blanche

def SuivreChemin(li):
    """Cette fonction prends en argument une liste de déplacement, et fais suivre ces déplacements à la tortue.
    Si un déplacement est impossible, la fonction - et la tortue - s'arrête. La fonction renvoie une durée d'éxécution."""
    i=0
    tps1=time.time()                                                            #Création d'un premier marqueur de temps 
    continuer=True                                                              #Initialisation du booléen continuer à True
    turtle.up()                                                                 #Si la tortue rencontre un mur, le booléen passe à False, ce qui entraine l'arrêt de la fonction
    while i<len(li) and continuer==True:
        if li[i]=="D":
            if droite()==False:
                continuer=False
        elif li[i]=="G":
            if gauche()==False:                                                 #Suivi de la liste de déplacement en appellant les fonctions correspondantes
                continuer=False                                                 #Si elles retournent False, la tortue ne peut pas se déplacer donc la fonction s'arrête
        elif li[i]=="H":
            if haut()==False:
                continuer=False
        elif li[i]=="B":
            if bas()==False:
                continuer=False
        i=i+1
    tps2=time.time()                                                            #Création d'un deuxième marqueur de temps à la fin de l'exploration
    duree=round(tps2-tps1,3)    
    turtle.down()
    return(duree)                                                               #Retour de la durée d'exploration

def inverserChemin(li):
    """Cette fonction prends en argument une liste de déplacement, et fais suivre ces déplacements à la tortue dans le sens inverse.
    Si un déplacement est impossible, la fonction - et la tortue - s'arrête. La fonction ne renvoie rien."""
    i=len(li)-1
    continuer=True
    while i>=0 and continuer==True:                                             #Parcours de la liste de déplacement en sens inverse 
        if li[i]=="D":
            if gauche()!=True:
                continuer=False
        elif li[i]=="G":
            if droite()!=True:
                continuer==False                                                #Suivi de la liste de déplacement en sens inverse. Si les fonctions appellées retournent False, 
        elif li[i]=="H":                                                        #Alors cela signifie que la tortue a renconrée un mur, et la fonction s'arrête 
            if bas()!=True:
                continuer==False
        elif li[i]=="B":
            if haut()!=True:
                continuer==False
        i=i-1


#PARTIE 3:
#
#Dans cette partie :
#
#Création d'une première méthode d'exploration, dite 'à l'aveugle'. Méthode très efficace, mais longue à réaliser.
#La tortue longe systématiquement le mur de gauche, et parcourt ainsi tout le labyrinthe en faisant demi tour aux impasses, jusqu'à trouver la sortie.
#On récupère la liste des déplacements suivis par la tortue sous la forme d'une liste.
#On se propose de faire refaire ces déplacements automatiquement à la tortue. L'exploration est ainsi plus rapide lorsque la tortue connait déjà le chemin.
#Bonus : Chemin le plus court --> Une extension lui est dédié (résodre tous types de labyrinthe selon le chemin le plus court)


def explorer():
    """Effectue l'exploration autonome de la tortue dans le labyrinthe, et compte le nombre d'impasses, de carrefours et de pas effectués dans un dictionnaire...
    Comptabilise le temps que la tortue met à explorer le labyrinthe. Sauvegarde le chemin exploré dans une liste. 
    Renvoie la liste du chemin suivi ainsi que le dictionnaire contenant les statistiques d'exploration."""
    copie=dicoJeu
    epaisseur=copie["Epaisseur des murs"]                                       #Récupération de l'épaisseur des murs et des coordonnées de départ dans une copie du dicoJeu
    sortie=copie["Sortie"]
    x_coo=turtle.xcor()
    y_coo=turtle.ycor()
    (i,j,copie)=pixel2cell(x_coo,y_coo,copie)                                   #Conversion des coordonnées en pixel de position de la tortue en coordonnées ligne/colonne
    liste_chemin=[]
    dico_stats={"Nombre de pas":0, "Nombre de demi-tours":0, "Nombre de fois passé par une impasse":0, "Nombre de fois passés par un carrefour":0} #Création d'un dico de statistiques
    turtle.up()
    tps1=time.time()                                                            #Création d'un premier marqueur de temps
    sortie=False
    while typeCellule(j,i,copie)!="Sortie":                                     #La boucle d'exploration s'arrête quand la tortue à atteint la sortie 
        x_coo=turtle.xcor()
        y_coo=turtle.ycor()
        (i,j,copie)=pixel2cell(x_coo,y_coo,copie)
        if typeCellule(j,i,copie)=="Sortie":                                    #Arrête directement la boucle si la tortue atteint la sortie, sans réaliser un mouvement de plus
            sortie=True
        elif typeCellule(j,i,copie)=="Entrée":
            droite()
            liste_chemin.append("D")
        if typeCellule(j,i,copie)=="Carrefour":
            dico_stats["Nombre de fois passés par un carrefour"]+=1             #Ajoute dans le dico de statistiques le nombre de carrefours et d'impasses 
        if typeCellule(j,i,copie)=="Impasse":
            dico_stats["Nombre de fois passé par une impasse"]+=1
        if (typeCellule(j,i,copie)=="Passage standard" or "Carrefour" or "Impasse") and sortie==False:
            if turtle.heading()==0.0:
                if haut()==False:
                    if droite()==False:
                        if bas()==False:
                            gauche()
                            liste_chemin.append("G")
                            dico_stats["Nombre de demi-tours"]+=1               #A chaque fois que la tortue arrive sur une nouvelle case, on regarde la direction selon laquelle elle est
                        else:                                                   #est positionnée. En fonction de cette direction, on lui ordonne d'aller sucessivement à gauche, si c'est
                            liste_chemin.append("B")                            #impossible tout droit, si c'est impossible à sa droite, et sinon de faire demi-tour derrière elle
                    else:
                        liste_chemin.append("D")                                #On ajoute le déplacement effctué dans la liste de déplacement
                else:
                    liste_chemin.append("H")                                    #Avec cette algorythme, la tortue colle sa main à gauche, et suit tout le temps le mur de gauche
            elif turtle.heading()==180.0:                                       #Cet algo trouvera forcément la sortie, tant qu'elle se trouve contre un mur, mais peut être lent
                if bas()==False:                                                #En effet, il peut faire 'tout le tour' du labyrinthe avant de trouver la sortie 
                    if gauche()==False:                                         #C'est pour cela que nous avons imaginé un algorythme plus performant plus loin.
                        if haut()==False:
                            droite()
                            liste_chemin.append("D")
                            dico_stats["Nombre de demi-tours"]+=1
                        else:
                            liste_chemin.append("H")
                    else:
                        liste_chemin.append("G")
                else:
                    liste_chemin.append("B")
            elif turtle.heading()==90.0:
                if gauche()==False:
                    if haut()==False:
                        if droite()==False:
                            bas()
                            liste_chemin.append("B")
                            dico_stats["Nombre de demi-tours"]+=1
                        else:
                            liste_chemin.append("D")
                    else:
                        liste_chemin.append("H")
                else:
                    liste_chemin.append("G")
            elif turtle.heading()==270.0:
                if droite()==False:
                    if bas()==False:
                        if gauche()==False:
                            haut()
                            liste_chemin.append("H")
                            dico_stats["Nombre de demi-tours"]+=1
                        else:
                            liste_chemin.append("G")
                    else:
                        liste_chemin.append("B")
                else:
                    liste_chemin.append("D")
        dico_stats["Nombre de pas"]+=1                
    turtle.down()   
    tps2=time.time()                                                            #Création d'un second marqueur de temps
    duree=round(tps2-tps1,3)
    dico_stats["Durée d'exploration"]=duree                                     #Affiche de la durée d'exploration 
    print()
    print("La liste des déplacements est :", liste_chemin)                      #Affiche de la liste de déplacement 
    print()
    for elem in dico_stats:
        print(elem,": ", dico_stats[elem], sep="")                              #Affichage des statistiques 
    return (liste_chemin,dico_stats["Durée d'exploration"])

#PARTIE 4:
#
#Première extension : Course de tortue :
#
#Dans cette partie :
#
#Création d'une nouvelle tortue d'une couleur différente ! Nommée indianaJones, elle permet d'explorer le labyrinthe de la sortie à l'entrée 
#Création d'une fonction d'exploration automatique similaire à celle de la partie précedente.
#Cependant, celle-ci ne garde que les fonctionnalités nécessaires à la course de tortue, et s'applique pour la deuxième tortue que l'on créé: indianaJones
#Les 4 fonctions directrices (droite, gauche, haut, bas) sont elles aussi redéfinies pour pouvoir être adaptés à cette nouvelle tortue


def explorer2():
    """Effectue l'exploration autonome de la tortue IndianaJones dans le labyrinthe, et compte le nombre d'impasses, de carrefours et de pas effectués dans un dictionnaire...
    Comptabilise le temps que la tortue IndianaJones met à explorer le labyrinthe. Sauvegarde le chemin exploré dans une liste. 
    Renvoie la liste du chemin suivi ainsi que le dictionnaire contenant les statistiques d'exploration.
    Utile dans le cas d'une course entre deux tortues."""
    copie=dicoJeu
    epaisseur=copie["Epaisseur des murs"]                                       #Récupération des valeurs d'épaisseur des murs et de coordonnées de départ via la copie du dicoJeu
    sortie=copie["Sortie"]
    x_coo=indianaJones.xcor()
    y_coo=indianaJones.ycor()
    (i,j,copie)=pixel2cell(x_coo,y_coo,copie)                                   #Conversion des coordonnées pixels de la tortue en lignes colonne
    turtle.up()
    tps1=time.time()
    while typeCellule(j,i,copie)!="Entrée":                                     #L'algo se poursuit tant que la tortue n'a pas atteint la case entrée (course en sens inverse)
        x_coo=indianaJones.xcor()
        y_coo=indianaJones.ycor()
        (i,j,copie)=pixel2cell(x_coo,y_coo,copie)
        if typeCellule(j,i,copie)=="Entrée":                                    #Si la tortue est arrivée à l'entrée, elle ne se déplace plus
            True
        elif typeCellule(j,i,copie)=="Sortie":                                  
            if gauche2()==False:
                bas2()
        elif typeCellule(j,i,copie)=="Passage standard" or "Carrefour" or "Impasse":
            if indianaJones.heading()==0.0:
                if haut2()==False:
                    if droite2()==False:
                        if bas2()==False:
                            gauche2()
            elif indianaJones.heading()==180.0:                                 #On suit la même méthode que celle décrite dans la fonction explorer()
                if bas2()==False:                                               #Les fonctions ont été ici clonés et reformulées pour pourvoir fonctionner avec la tortue IndianaJones
                    if gauche2()==False:
                        if haut2()==False:
                            droite2()
            elif indianaJones.heading()==90.0:
                if gauche2()==False:
                    if haut2()==False:
                        if droite2()==False:
                            bas2()
            elif indianaJones.heading()==270.0:
                if droite2()==False:
                    if bas2()==False:
                        if gauche2()==False:
                            haut2()
    tps2=time.time() 
    diff=round(tps2-tps1,3)                                                     #Calcul et retour de la durée d'exploration d'IndianaJones, en arrondissant le temps à 3 décimales
    return diff
                            

def gauche2():
    """A l'aide de cell2pixel et typeCellule, cette fonction va analyser la possibilité pour la tortue idianaJones de se déplacer
    à sa gauche ou non, en rencontrant des Cellules spéciales (ici Entree par exemple) la tortue va changer de couleur.
    La fonction renverra une variable de type booleennes: False ou rien si le déplacement est possible (ou Bravo si la tortue s'est échappée)."""
    indianaJones.color("black")
    copie=dicoJeu
    epaisseur=copie["Epaisseur des murs"]                                       #Récupération des coordonnées de départ de de l'épaisseur des murs via une copie du dicoJeu
    sortie=copie["Sortie"]
    entree=copie["Entrée"]
    x_coo=indianaJones.xcor()
    y_coo=indianaJones.ycor()                                                   #Conversion des coordonnés de la tortue en ligne / colonne
    (i,j,copie)=pixel2cell(x_coo,y_coo,copie)               
    if typeCellule(j,i-1,copie)=="Mur" or typeCellule(j,i-1,copie)=="Sortie":
        turtle.color("red")                                                     #Si la case à gauche est un mur ou la sortie, IndianaJones ne peut pas y aller
        return False                                                            #Il rougit, ne bouge pas, et retourne False
    else:
        indianaJones.setheading(180)
        indianaJones.forward(epaisseur)
        x_coo=indianaJones.xcor()
        y_coo=indianaJones.ycor()
        (i,j,copie)=pixel2cell(x_coo,y_coo,copie)
        if i==entree[1] and j==entree[0]:                                       #Si la case d'arrivée est l'entrée, IndianaJones verdit et affiche un message de réussite
            indianaJones.color("green")
            print("Bravo, tu t'es échappé !")

def droite2():
    """A l'aide de cell2pixel et typeCellule, cette fonction va analyser la possibilité pour la tortue idianaJones de se déplacer
    à sa droite ou non, en rencontrant des Cellules spéciales (ici Entree par exemple) la tortue va changer de couleur.
    La fonction renverra une variable de type booleennes: False ou rien si le déplacement est possible (ou Bravo si la tortue s'est échappée)."""
    indianaJones.color("black")
    copie=dicoJeu
    epaisseur=copie["Epaisseur des murs"]                                       #Récupération des coordonnées de départ de de l'épaisseur des murs via une copie du dicoJeu
    sortie=copie["Sortie"]
    entree=copie["Entrée"]
    x_coo=indianaJones.xcor()
    y_coo=indianaJones.ycor()                                                   #Conversion des coordonnés de la tortue en ligne / colonne
    (i,j,copie)=pixel2cell(x_coo,y_coo,copie)
    if typeCellule(j,i+1,copie)=="Mur" or typeCellule(j,i+1,copie)=="Sortie":
        print("Erreur ! Vous essayer de sortir du labyrinthe !")
        indianaJones.color("red")                                               #Si la case à droite est un mur ou la sortie, IndianaJones ne peut pas y aller
        return False                                                            #Il rougit, ne bouge pas, et retourne False
    else:
        indianaJones.setheading(0)
        indianaJones.forward(epaisseur)
        x_coo=indianaJones.xcor()
        y_coo=indianaJones.ycor()
        (i,j,copie)=pixel2cell(x_coo,y_coo,copie)
        if i==entree[1] and j==entree[0]:                                       #Si la case d'arrivée est l'entrée, IndianaJones verdit et affiche un message de réussite
            indianaJones.color("green")
            print("Bravo, tu t'es échappé !")



def bas2():
    """A l'aide de cell2pixel et typeCellule, cette fonction va analyser la possibilité pour la tortue idianaJones de se déplacer
    en bas d'elle meme ou non, en rencontrant des Cellules spéciales (ici Entree par exemple) la tortue va changer de couleur.
    La fonction renverra une variable de type booleennes: False ou rien si le déplacement est possible (ou Bravo si la tortue s'est échappée)."""
    indianaJones.color("black")
    copie=dicoJeu
    epaisseur=copie["Epaisseur des murs"]                                       #Récupération des coordonnées de départ de de l'épaisseur des murs via une copie du dicoJeu
    sortie=copie["Sortie"]
    entree=copie["Entrée"]
    x_coo=indianaJones.xcor()
    y_coo=indianaJones.ycor()                                                   #Conversion des coordonnés de la tortue en ligne / colonne
    (i,j,copie)=pixel2cell(x_coo,y_coo,copie)
    if typeCellule(j+1,i,copie)=="Mur"or typeCellule(j+1,i,copie)=="Sortie":
        print("Erreur ! Vous essayer de sortir du labyrinthe !")
        indianaJones.color("red")                                               #Si la case en bas est un mur ou la sortie, IndianaJones ne peut pas y aller
        return False                                                            #Il rougit, ne bouge pas, et retourne False
    else:
        indianaJones.setheading(270)
        indianaJones.forward(epaisseur)
        x_coo=indianaJones.xcor()
        y_coo=indianaJones.ycor()
        (i,j,copie)=pixel2cell(x_coo,y_coo,copie)
        if i==entree[1] and j==entree[0]:                                       #Si la case d'arrivée est l'entrée, IndianaJones verdit et affiche un message de réussite
            indianaJones.color("green")
            print("Bravo, tu t'es échappé !")

            

def haut2():
    """A l'aide de cell2pixel et typeCellule, cette fonction va analyser la possibilité pour la tortue idianaJones de se déplacer
    en haut d'elle meme ou non, en rencontrant des Cellules spéciales (ici Entree par exemple) la tortue va changer de couleur.
    La fonction renverra une variable de type booleennes: False ou rien si le déplacement est possible (ou Bravo si la tortue s'est échappée)."""
    indianaJones.color("black")
    copie=dicoJeu
    epaisseur=copie["Epaisseur des murs"]                                       #Récupération des coordonnées de départ de de l'épaisseur des murs via une copie du dicoJeu
    sortie=copie["Sortie"]
    entree=copie["Entrée"]
    x_coo=indianaJones.xcor()
    y_coo=indianaJones.ycor()
    (i,j,copie)=pixel2cell(x_coo,y_coo,copie)                                   #Conversion des coordonnés de la tortue en ligne / colonne
    if typeCellule(j-1,i,copie)=="Mur" or typeCellule(j-1,i,copie)=="Sortie":
        indianaJones.color("red")                                               #Si la case en bas est un mur ou la sortie, IndianaJones ne peut pas y aller
        print("Erreur ! Vous essayer de sortir du labyrinthe !")                #Il rougit, ne bouge pas, et retourne False
        return False
    else:
        indianaJones.setheading(90)
        indianaJones.forward(epaisseur)
        x_coo=indianaJones.xcor()
        y_coo=indianaJones.ycor()
        (i,j,copie)=pixel2cell(x_coo,y_coo,copie)
        if i==entree[1] and j==entree[0]:
            indianaJones.color("green")                                         #Si la case d'arrivée est l'entrée, IndianaJones verdit et affiche un message de réussite
            print("Bravo, tu t'es échappé !")

def eteindre(): 
    """Ferme la fenêtre turtle"""                                               #Si appellée, ferme la fenêtre turtle
    turtle.bye()

def createTurtle():
    """ Crée la nouvelle tortue indianaJones et lui fais prendre position à la cellule de sortie du labyrinthe."""
    indianaJones.color("hotpink")                                               #Créé une nouvelle tortue, nommée IndianaJones, de couleur rose
    indianaJones.up()
    indianaJones.goto(c,d)                                                      #Déplace indianaJones jusqu'aux coordonnées de sortie 
    var=explorer2()
    return var                                                                  #Retourne le temps d'exploration


#PARTIE 4:
#
#Deuxième extension : Chemin le plus court / Chemin parfait :
#
#Dans cette partie :
#
#Création de fonctions de conversions :
#Conversion d'une seule cellule selon sa numérotation dans le labyrinthe, avec ses coordonnées ligne / cellule
#Création d'un dictionnaire repertoriant pour chaque cellule (clés), la numérotation des cellules adjacentes n'étant pas des murs
#Création d'une deuxième fonction d'exploration, qui définit systématiquement le chemin le plus court vers la sortie
#Outils de traduction permettant d'obtenir une liste de déplacements en recevant en argument la liste des cases numérotées a emprunter
#


def chemin_plus_court(D,depart,arrivee):
    """Reçois en argument un dictionnaire associant cases numérotés à leurs cases adjacentes pouvant être parcourues, numérotées elles aussi, ainsi que la numérotation entrée & sortie.
    Parcourt ce dictionnaire, et renvoie la liste des cases à suivre (numérotées) pour relier le plus rapidement possible l'entrée à la sortie"""
    pere={}
    visite={}
    for elt in D.keys():                                                        #Reçois en argument un dictionnaire associant des clés (qui repréentent le numéro des cellules de 0 à la 
        pere[elt]=None                                                          #numéro (colonne*ligne)) aux numéros de cellules voisines vides (donc pas des murs), ainsi que les coo entrée/sortie
        visite[elt]=False                                                                             
    file=[depart]                                                               #Initialisation du dico Pere : Toute cellule (sommet) à pour "père" None                                                     
    visite[depart]=True                                                         #Initialisation du dico Visité : Toute cellule (somme) a pour valeur False                                                         
    fini=False                                                                  #Initialisation de la file d'attente à 0
    while file!=[] and fini==False:                                             #On met dans la liste en dernière position la cellule (sommet) de départ                                             
        X=file.pop(0)                                                           # On marque le sommet de départ comme visité                                                          
        for Y in D[X]:                                                          
            if visite[Y]==False:                                                #Tant que la file d'attente n'est pas vide et que fini est False:
                file.append(Y)                                                  #X <- Défiler la file d'attente                                                  
                visite[Y]=True                                                  #Pour chaque cellule Y voisine de X, et si Y n'a pas encore été visité :                                                
                pere[Y]=X                                                       #On place Y en file d'attente en dernière position, on la marque comme visitée dans le dico Visité et on enregistre son 'père' (donc X) dans le dico Père
                if Y==arrivee:                                                  #Si Y est le sommet d'arrivée, c'est terminé. On met fini à True
                    fini=True
    if fini==True:
        chemin=[arrivee]
        sommet=arrivee
        while sommet!=depart:                                                   #Une fois que c'est terminé, on remonte la file des "père" pour obtenir le chemin de l'arrivée vers le départ
            sommet=pere[sommet]                                                 #On renvoie la liste correspondante au chemin du départ vers l'arrivée 
            chemin.append(sommet)
        chemin.reverse()
        return chemin
    else:
        return []                                                               #S'il n'y a pas de chemin possible, on renvoie une liste vode []


def coo2num(ligne, colonne, dicoJeu):
    """Convertit les coordonnées d'une cellule, reçues en arguments, en la numérotation de cette cellule dans le labyrinthe. Ne modifie pas le dicoJeu reçu en argument."""
    laby=dicoJeu["Laby"]                                                        #Récupération de la strucute du labyrinthe via le dictionnaire passé en argument
    nb_colonne=len(laby[0])                                                     #Récupération du nombre de ligne et du nombre de colonne
    nb_ligne=len(laby)                                                          
    numero=nb_colonne*ligne+colonne                                             #Conversion des coordonnées ligne/colonne en la numérotation de la case, de 1 à (ligne * colonne)
    return(numero)


def matrice2num(dicoJeu):
    """Reçois en argument le dictionnaire dicoJeu. Renvoit un dictionnaire associant toutes les cases numérotées du labyrinthe (clés) avec la numérotation de toutes leurs cases
    adjacentes n'étant pas des murs. Utilise la fonction coo2num(). Retourne également la numérotation des cases de l'entrée et de la sortie."""
    laby=dicoJeu["Laby"]
    entree=dicoJeu["Entrée"]                                                    #Récupération de l'entrée, de la sortie, et de la structure du labyrinthe via le dico mis en argument
    sortie=dicoJeu["Sortie"]
    dicoRetour={}
    case=0
    id_ligne=0
    id_colonne=0
    for ligne in laby:
        id_colonne=0
        for colonne in ligne:
            liste=[]
            if id_ligne==sortie[0] and id_colonne==sortie[1]:                   #On parcourt tous les élements de notre labyrinthe. Si la cellule est l'entrée ou la sortie, on la stocke
                case_sortie=case
            if id_ligne==entree[0] and id_colonne==entree[1]:
                case_entree=case
            if typeCellule(id_ligne+1,id_colonne,dicoJeu)!="Mur":               #On vérifie pour chaque cellule combien de cases adjacentes sont des passages
                liste.append(coo2num(id_ligne+1,id_colonne,dicoJeu))            #On stocke dans un dictionnaire toutes les cases adjacentes disponibles, pour chacunes des cellules
            if typeCellule(id_ligne-1,id_colonne,dicoJeu)!="Mur":               #Les clés et les cellules adjacentes sont notés avec leur numérotation de 1 à (ligne * colonne)
                liste.append(coo2num(id_ligne-1,id_colonne,dicoJeu))
            if typeCellule(id_ligne,id_colonne+1,dicoJeu)!="Mur":
                liste.append(coo2num(id_ligne,id_colonne+1,dicoJeu))
            if typeCellule(id_ligne,id_colonne-1,dicoJeu)!="Mur":
                liste.append(coo2num(id_ligne,id_colonne-1,dicoJeu))
            dicoRetour[case]=liste
            case+=1
            id_colonne+=1
        id_ligne+=1
    return case_entree, case_sortie, dicoRetour                                 #Retour du numéro de l'entrée, de la sortie, et de la structure du labyrinthe en format numérotation
            

def num2direction(liste,dicoJeu):
    """Reçois en argument le dictionnaire dicoJeu et une liste de numérotations de cases traduisant le chemin le plus court pour relier l'entrée à la sortie.
    Renvoit une liste de déplacement (D,H,G,B) traduisant le chemin le plus court pour relier l'entrée à la sortie."""
    liste_deplacement=[]
    i=0
    (ligne,colonne)=taille_laby(dicoJeu)                                        #Récupération du nombre de ligne et de colonne de notre labyrinthe
    while i<len(liste)-1:
        if liste[i]==liste[i+1]-1:
            liste_deplacement.append("D")                                       #Convertit le chemin reçu en terme de numérotation, en une liste de déplacement
        elif liste[i]==liste[i+1]+1:                                            #Pour cela, on regarde si l'élement suivant correspond à l'élement de gauche, de droite, haut, ou bas
            liste_deplacement.append("G")
        elif liste[i]==liste[i+1]+colonne:
            liste_deplacement.append("H")
        else:
            liste_deplacement.append("B")
        i+=1                                                                    #Retour de la liste des déplacements 
    return liste_deplacement                                                    
    

#PARTIE 4:
#
#Troisième extension : Création d'une interface :
#
#Dans cette partie :
#
#Création d'un menu à choix, filtrant les réponses du joueur autant de fois que celui-ci souhaite rejouer
#Pour chaque option du menu, le joueur peut recommmencer le mini-jeu (course, exploration automatique et manuelle...)
#Affichage de statistiques ! Pour les explorations automatiques, le nombre de pas, de carrefours, d'impasses...
#Introduction de la notion du temps ! On compare le temps d'exploration durant la course, ou selon les méthodes d'explorations. En mode manuel, le joueur peut aussi connaitre son temps
#Si le joueur souhaite jouer dans un autre labyrinthe, l'écran s'efface et la liste des labyinthes s'affiche dans la console. Prêt pour un nouveau jeu !
#

def menu():
    """Affiche textuellement le menu de tous les choix possibles dans la console.
    Filtre la réponse de l'utilisateur jusqu'à ce qu'elle corresponde.
    Renvois le choix de l'utilisateur"""
    print()
    print("Différents choix :")
    print("Mode manuel : 'a' ")
    print("Exploration automatique par recherche à l'aveugle : 'b' ")           #Affichage dans la console de tous les choix possibles du menu
    print("Exploration automatique par chemin le plus court : 'c' ")
    print("Course de tortues : 'd' ")
    print("Changer de labyrinthe : 'e' ")
    print("Arrêter l'aventure : 'f' ")
    choix=input("Entrez votre choix :")
    if choix=="a":
        print("Attention ! Le mode manuel implique de fermer la fenêtre quand vous avez terminé l'exploration ! L'aventure s'arrête alors.")    #Mise en garde pour le mode manuel :
        print("Il est conseillé de garder ce choix pour la fin. En êtes vous sûr ?")
        choix=input("Entrez votre choix (remettre 'a' si vous êtes sûr de votre choix):")
    print()
    while choix!="a" and choix!="b" and choix!="c" and choix!="d" and choix!="e" and choix!="f":                    #Filtrage du choix. Le joueur ne peut répondre qu'un des 6 choix
        print("Entrée non reconnue ! Différents choix :")
        print("Mode manuel : 'a' ")
        print("Exploration automatique par recherche à l'aveugle : 'b' ")
        print("Exploration automatique par chemin le plus court : 'c' ")
        print("Course de tortues : 'd' ")
        print("Changer de labyrinthe : 'e' ")
        print("Arrêter l'aventure : 'f' ")
        choix=input("Entrez votre choix :")
        if choix=="a":
            print("Attention ! Le mode manuel implique de fermer la fenêtre quand vous avez terminé l'exploration ! L'aventure s'arrête alors.")
            print("Il est conseillé de garder ce choix pour la fin. En êtes vous sûr ?")
            choix=input("Entrez votre choix (remettre 'a' si vous êtes sûr de votre choix) :")
            print()
    return choix                                                                                                    #La fonction renvoie le choix de l'utilisateur 
        
    
    
##Programme principal:
    
rejouer=True                                                #Initialisation du booléen rejouer, modifié si le joueur souhaite quitter le jeu
while rejouer==True:
    creer=False
    liste_compteur=[]                                       #Initiatilsation du dicoJeu ainsi que de plusieurs listes vides. Elles seront modifiées par certains fonctions sans arguments
    liste_chemin=[]
    dicoJeu={}
    fichier=input("Entrez le nom du fichier : ")            #Récupération du nom du labyrinthe 
    print()
    labyrinthe=labyFromFile(fichier)
    afficheTextuel(labyrinthe,dicoJeu)                      #Affichage textuel et graphique du labyrinthe
    afficheGraphique(labyrinthe,dicoJeu)
    coord_entree=dicoJeu["Entrée"]                          #Récupération des coordonnées d'entrée et de sortie
    coord_sortie=dicoJeu["Sortie"]                          #Création de 4 variables a,b,c,d, contenant les informations de lignes et de colonnes de l'entrée et de la sortie 
    a=coord_entree[0]
    b=coord_entree[1]
    c=coord_sortie[0]
    d=coord_sortie[1]
    a,b,dicoJeu=cell2pixel(a,b,dicoJeu)
    c,d,dicoJeu=cell2pixel(c,d,dicoJeu)                     #Conversion en pixel des 4 mêmes coordonnées 
    turtle.up()
    tt.goto(a, b)                                           #Positionnement de la tortue à l'entrée 
    turtle.down()
    choix="b"
    while choix in ["b","c","d"]:                           #Filtrage du choix
        choix=menu()
        if choix=="f": #Arrêt de la fonction
            print("Fin de l'aventure ! En espérant vous revoir bientôt !")          #Sortie des deux boucles et fin du programme si l'utilisateur choisit de quitter l'aventure 
            rejouer=False
        elif choix=="a": #Exploration automatique 
            tps10=time.time()                               #Création d'un premier marqueur temporel, marquant le début de l'exploration manuelle 
            rejouer=False
            # key bindings
            tt.onkeypress(gauche, "Left")
            tt.onkeypress(droite, "Right")                  #Appel des fonctions droite, gauche, haut et bas par pression des touches du clavier 
            tt.onkeypress(haut, "Up")
            tt.onkeypress(bas, "Down")
            tt.onkeypress(eteindre, "x")
            #définition du pavé numérique qui va servir au deplacement de notre tortue en monde automatique
            #et du bouton x pour eteindre la fenetre
            tt.listen()
            # start loop
            tt.mainloop()
            tps20=time.time()                               #Création du deuxième marqueur temporel. Calcul du temps d'exloration manuel avec 3 décimales. 
            dureeManu=round(tps20-tps10,3)
            print("Félicitation ! Tu as trouvé la sortie en",dureeManu,"secondes !")
            print("Fin de l'aventure ! En espérant vous revoir bientôt !")                      #Affichage du temps d'exploration
            rejouer=False                                                                       #Sortie des deux boucles, et fin de l'aventure
        elif choix=="c": #Algorythme de plus court chemin
            recommencer=True
            while recommencer==True:                                                    #Création d'une boucle. Le joueur peut recommencer l'exploration automatique plusieurs fois 
                turtle.speed(1)
                (entree, sortie, dicoRetour)=matrice2num(dicoJeu)
                liste_dep=chemin_plus_court(dicoRetour, entree, sortie)
                liste_dep2=num2direction(liste_dep,dicoJeu)                             #Appel des fonctions de conversion pour préparer l'exploration 
                turtle.up()
                tt.goto(a, b)                                                           #Positionnement de la tortue au départ 
                turtle.down()                                   
                tps_explo=SuivreChemin(liste_dep2)                                      #La tortue résoud le labyrinthe, récupération du temps d'exploration 
                print()
                print("La liste des déplacements optimisés est :", liste_dep2)
                print()
                print("Avec cet algo, la durée d'exploration est de", tps_explo, "secondes. C'est bien plus rapide que l'algo 'à l'aveugle' !")
                print()
                rep=input("Voulez vous recommencer ? Oui/Non ")
                while rep!="Oui" and rep!="Non":
                    rep=input("Entrée non reconnue ! Voulez vous recommencer ? Oui/Non ")           #Filtrage pour savoir si l'utilisateur souhaite recommencer ou non l'exploration
                print()
                turtle.speed(0)
                if rep=="Non":
                    recommencer=False
                turtle.up()
                tt.goto(a, b)
        elif choix=="b": #Exploration à l'aveugle 
            turtle.speed(3)
            recommencer=True                                                    #Création d'une boucle pour permettre plusieurs explorations
            while recommencer==True:
                liste_chemin,duree=explorer()                                   #Récupération de la liste de déplacement et du temps d'exploration, pendant que la tortue explore 
                print()
                rep=input("Voulez vous recommencer ? Oui/Non ")
                while rep!="Oui" and rep!="Non":
                    rep=input("Entrée non reconnue ! Voulez vous recommencer ? Oui/Non ")           #Filtrage pour savoir si l'utilisateur souhaite recommencer ou non l'exploration
                print()
                if rep=="Non":
                    recommencer=False
                turtle.up()
                tt.goto(a, b)
                turtle.down()
            suivre=input("Voulez vous faire suivre automatiquement son chemin d'exploration à la tortue ? Elle l'a gardée en mémoire ! Oui/Non ")
            while suivre!="Oui" and suivre!="Non":
                suivre=input("Entrée non reconnue ! Voulez vous faire suivre automatiquement son chemin d'exploration à la tortue ? Elle l'a gardée en mémoire ! Oui/Non ")
            print()
            if suivre=="Oui":                                                   #Si l'utilisateur le souhaite, la tortue suit automatiquement le chemin de son exploration précedente
                turtle.up()                                                     #qu'elle a gardée en mémoire, grâce à la fonction suivreChemin()
                tt.goto(a, b)
                turtle.down()
                SuivreChemin(liste_chemin)
            turtle.speed(0)
            print()
        elif choix=="d": #Course de tortue
            courseAgain="oui"
            while courseAgain=="oui":                                   #Création d'une boucle, pour permettre au joueur de faire plusieurs courses 
                turtle.speed(3)
                indianaJones=turtle.Turtle()
                duree2=createTurtle()                                   #IndianaJones part en première. On récupère son temps d'exploration
                turtle.up()
                turtle.goto(a, b)
                turtle.down()
                liste_chemin,duree=explorer()                           #La tortue initiale part ensuite. On récupère la liste de déplacements et le temps d'exploration
                print()
                print("La première tortue (chemin inverse) a réussie à retrouver la sortie en", duree2, "secondes.")
                print("La deuxième tortue (chemin normal) a réussie à retrouver l'entrée en", duree, "secondes.")
                print()
                if duree<duree2:
                    print("La gagnante de la course est donc la seconde tortue (chemin normal)!")           #On compare les deux temps. La tortue gagnante est affichée dans la console
                else:
                    print("La gagnante de la course est donc la première tortue (chemin inverse) !")
                turtle.speed(0)
                courseAgain=input("Voulez vous recommencer la course ? 'oui'/'non' : ")
                while courseAgain!="oui" and courseAgain!="non":
                    courseAgain=input("Entrée non reconnue ! Voulez vous recommencer la course ? 'oui'/'non' : ")   #Filtrage pour le départ d'une nouvelle course 
            print()
        elif choix=="e": #Changement de labyrinthe 
            turtle.clearscreen()                                        #Reset de la fenêtre 
            file=open('Liste_laby.txt','r')
            text=file.read()                                            #Récupération de la liste de tous les labyrinthes existants / créés par le joueur 
            file.close()
            print(text)                                                 #Affichage de la liste de tous les labyrinthes 
            print()

#PARTIE 4:
#
#Quatrième extension : Création de labyrinthe par l'utilisateur :
#
#Dans cette partie :
#
# --> Voir le fichier création de labyrinthe, présent dans le dossier zip
#
#Permet à l'utilisateur de créer son propre labyrinthe. Il peut choisir le nombre de lignes/colonnes, et définir autant d'entrées et de sortie qu'il le souhaite
#Le programme affiche textuellement le labyrinthe dans la console.
#Le programme créé un fichier .laby , qui pourra ensuite être utilisé dans ce programme complet
#Mise à jour du fichier .txt contenant la liste de tous les labyrinthes. Cela permet au joueur de savoir avec quel labyrinthe il a la possibilité de jouer.




                
    


    

        










    
    






   

        
        

