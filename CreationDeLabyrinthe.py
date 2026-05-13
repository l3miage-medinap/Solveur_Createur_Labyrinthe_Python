#CARPENTIER RODRIGUE
#MEDINA PIERRE

#Importation des modules nécessaires au programme.
#Turtle pour la partie graphique, copy pour la copie en profondeur de liste, floor pour le calcul de la partie entière.

import turtle
import copy
from math import floor

#Création du labyrinthe - Fonctions pour le desssin du labyrinthe, l'entrée, la sortie, et la conversion pixel vers cellules et réciproquement. 

def taille_laby(dicoJeu):
    """Renvoie la taille du labyrinthe d'un fichier dont le nom est mis en argument (le nombre de ligne et de colonnes)."""
    laby=dicoJeu["Laby"]    #Récupération de la liste associée à la clé "Laby" dans le dictionnaire
    colonne=len(laby[0])    #Mesure de la longueur de la première sous-liste de la liste totale, pour connaître la longeur d'une ligne, donc le nombre de colonnes.
    ligne=len(laby)         #Mesure de la longeur totale de la liste (=combien de sous-liste, donc de lignes, sont présentes)
    return(ligne, colonne)

        
def remplissage(n):
    """Crée un carré de taille n par n et le remplis d'une couleur unie."""
    turtle.speed(0)
    turtle.begin_fill()     #Début de définition de zone à "colorier"
    for i in range(0, 4):   #Tracage du carré
        turtle.forward(n)
        turtle.right(90)
    turtle.forward(n)       #Avancement au début de la case suivante, pour ne pas colorier tout le temps la même case
    turtle.end_fill()       #Fin de définition de zone à "colorier"

def creerQuadrillage():
    """Créé un quadrillage de taille ligne par colonne. Créé également un bouton violet à gauche du quadrillage. Affiche les règles du jeu."""
    i=int(input("Entrez le nombre de lignes de votre labyrinthe : "))
    j=int(input("Entrez le nombre de colonne de votre labyrinthe: "))
    var_ligne.append(i)     #Stockage des valeurs i,j dans deux listes, afin de pouvoir y avoir accès ultérieurement depuis des fonctions ne pouvant pas prendre d'arguments 
    var_col.append(j)       #autres que les coordonnées de la tortue (onscreenclick)
    print()
    print("Quelques consignes : Pour créer des murs, appuyez sur les cases que vous souhaitez transformer en mur. Elles deviendront noires.")
    print("Une fois les murs terminés, cliquer sur le bouton violet. Vous pouvez alors cliquer sur toutes les cases que vous souhaitez transformer en entrée. Elles deviendront rouges.")
    print("Une fois la/les entrées terminées, re-cliquez sur le bouton violet. Vous pouvez alors cliquer sur toutes les cases que vous souhaitez transformer en sorties. Elles deviendront vertes.")
    print("Une fois satisfait de votre labyrinthe, vous pouvez cliquer une dernière fois sur le bouton violet pour lancer la suite du programme.")
    print("Attention ! N'oubliez pas de construire 4 murs et au minimum une entrée et une sortie à votre labyrinthe !")
    turtle.speed(0)
    turtle.up()
    turtle.goto(-200,200)                   #Retour au début du quadrillage 
    turtle.down()
    id_ligne=0
    id_col=0
    while id_ligne<=i:                      #Tracage de toutes les lignes du labyrinthe
        turtle.forward(40*j)
        turtle.up()
        id_ligne+=1
        turtle.goto(-200,200-id_ligne*40)
        turtle.down()
    turtle.up()
    turtle.goto(-200,200)                   #Retour au début du quadrillage 
    turtle.down()
    turtle.right(90)
    while id_col<=j:                        #Tracage de toutes les colonnes du labyrinthe
        turtle.forward(40*i)
        turtle.up()
        id_col+=1
        turtle.goto(-200+id_col*40,200)
        turtle.down()
    turtle.up()
    turtle.color("purple")                  #Tracage du bouton violet
    turtle.goto(-240,200)
    turtle.down()
    remplissage(40)
    turtle.color("black")
    turtle.up()
    turtle.goto(-200,200)                   #Retour au début du quadrillage
    turtle.down()
    return (i,j)
    

def cell2pixelCreation(i,j):
    """Convertit des coordonnées i,j (respectivement lignes et colonnes) reçues en argument en leurs coordonnées x et y de pixels."""
    epaisseur=40
    coord_depart=[-200,200]
    pixel_x=(j+1)*epaisseur             #Convertion des cellules en pixel (on prends le pixel du coin supérieur gauche)
    pixel_y=-(i)*epaisseur
    pixel_x=coord_depart[0]+pixel_x     #Prise en compte des coordonnées de départ du labyrinthe (ici, on ne commence pas à tracer le labyrinthe depuis 0,0)
    pixel_y=coord_depart[1]+pixel_y
    return(pixel_x, pixel_y)


def pixel2cellCreation(x,y):
    """Convertit des coordonnées x,y reçues en argument en leurs coordonnées i et j de pixels (respectivement lignes et colonnes)."""
    epaisseur=40
    coord_depart=[-200,200]
    colonne=(x-coord_depart[0])/epaisseur               #Convertion des pixels en cellule (il y a 'epaisseur' fois un pixel dans une cellule) par rapport aux coords de départ
    ligne=(y-coord_depart[1])/epaisseur
    return (floor(abs(colonne)),floor(abs(ligne)))      #Passage à la valeur absolue quand les coordonnées x y sont dans des cadrans négatifs
                                                        #Passage à la partie entière pour récupérer des numéro de ligne/colonne entiers
def entree(x,y):
    """Appellée quand l'utilisateur souhaite définir l'entrée. Colore la/les case(s) d'entrée(s) en rouge, et modifie le fichier liste_tot pour y stocker les coordonnées de l'entrée."""
    ligne=var_ligne[0]                                              #Récupération du nombre de lignes via les listes définies precedemmment 
    col=var_col[0]
    borne_y_max=200-(ligne)*40
    borne_x_max=-200+(col)*40
    if x>-280 and x<-240 and y>160 and y<200:                       #Si l'utilisateur clique sur le bouton, appel de la fonction sortie
        turtle.onscreenclick(sortie)
    elif x>-200 and y<200 and x<borne_x_max and y>borne_y_max:      #Sinon, on vérifie que son click se trouve bien dans le labyrinthe
        (colonne,ligne)=pixel2cellCreation(x,y)                     #Récupération des coordonnées ligne/colonne pour le stockage 
        turtle.up()
        (xco,yco)=cell2pixelCreation(ligne,colonne)                 #Récupération des coordonnées du coin supérieur gauche pour le remplissage coloré               
        turtle.goto(xco,yco)
        turtle.down()
        turtle.color("red")                                         #Coloration de l'entrée en rouge  
        remplissage(40)
        turtle.color("black")
        liste_entree=[ligne,colonne]                                #Stockage de la liste_entree contenant les coordonnées de l'entrée dans la liste_tot
        liste_tot.append(liste_entree)                              
    else:
        print("Hors du quadrillage")
    
def sortie(x,y):
    """Appellée quand l'utilisateur souhaite définir la sortie. Colore la/les case(s) de sotie(s) en vert, et modifie le fichier liste_tot pour y stocker les coordonnées de la sortie."""
    ligne=var_ligne[0]                                              #Récupération du nombre de lignes via les listes définies precedemmment 
    col=var_col[0]
    borne_y_max=200-(ligne)*40
    borne_x_max=-200+(col)*40
    if x>-280 and x<-240 and y>160 and y<200:                       #Si l'utilisateur clique sur le bouton, labyrinthe terminée. Désactivation du onscreenclic.
        turtle.onscreenclick(None)                                  #Fermeture de la fenêtre et appel de la fonction suite() pour la conversion en fichier du labyrinthe
        eteindre()
        suite()
    elif x>-200 and y<200 and x<borne_x_max and y>borne_y_max:      #Sinon, on vérifie que son click se trouve bien dans le labyrinthe
        (colonne,ligne)=pixel2cellCreation(x,y)                     #Récupération des coordonnées ligne/colonne pour le stockage
        turtle.up()
        (xco,yco)=cell2pixelCreation(ligne,colonne)                 #Récupération des coordonnées du coin supérieur gauche pour le remplissage coloré
        turtle.goto(xco,yco)
        turtle.down()
        turtle.color("green")                                       #Coloration de la sortie en vert 
        remplissage(40)
        turtle.color("black")
        liste_sortie=[ligne,colonne]                                #Stockage de la liste_sortie contenant les coordonnées de la sortie dans la liste_tot
        liste_tot.append(liste_sortie)
    else:
        print("Hors du quadrillage")


def testClicCreation(x,y):
    """Appellée quand l'utilisateur souhaite définir les murs du labyrinthe. Colore les cases de murs en noir, et modifie le fichier liste_tot pour y stocker les coordonnées des murs."""
    ligne=var_ligne[0]                                              #Récupération du nombre de lignes via les listes définies precedemmment 
    col=var_col[0]
    borne_y_max=200-(ligne)*40
    borne_x_max=-200+(col)*40
    if x>-280 and x<-240 and y>160 and y<200:                       #Si l'utilisateur clique sur le bouton, murs terminés. Appel de la fonction entree() pour définir l'entrée
        turtle.onscreenclick(entree)        
    elif x>-200 and y<200 and x<borne_x_max and y>borne_y_max:      #Sinon, on vérifie que son click se trouve bien dans le labyrinthe
        (colonne,ligne)=pixel2cellCreation(x,y)                     #Récupération des coordonnées ligne/colonne pour le stockage
        turtle.up()
        (xco,yco)=cell2pixelCreation(ligne,colonne)                 #Récupération des coordonnées du coin supérieur gauche pour le remplissage coloré
        turtle.goto(xco,yco)
        turtle.down()
        remplissage(40)                                             #Coloration des murs en noir (par défaut) 
        copie=list(liste_tot[ligne])
        copie[colonne]=1
        liste_tot[ligne]=copie
    else:
        print("Hors du quadrillage")                                #Modification de la liste_totale pour remplacer le 0 par un 1 à la bonne position 
        
        
def eteindre():
    """Effectue un reset total de la fenêtre graphique si appellée."""
    turtle.reset()

def creerLaby():
    """Créé un quadrillage puis une liste adaptée à la taille du labyrinthe choisi. Permet ensuite à l'utlisateur de cliquer sur les cases du quadrillage qu'il souhaite modifier."""
    (i,j)=creerQuadrillage()                                        #Appel de la fonction Quadrillage pour dessiner la structure vide du labyrinthe
    liste_ligne=j*[0]
    for k in range(0,i):                                            #Création de la liste_totale constituée uniquement de 0, que l'on modifiera tout au long de la création
        liste_tot.append(liste_ligne)
    turtle.onscreenclick(testClicCreation)                          #Appel de la fonction responsable de la création des murs à l'aide d'un simple clic

#Récupération de la liste de structure du labyrinthe créée par l'utilisateur.
#Conversion en liste sous le bon format (X,#,.,x) et enregistrement en un fichier .laby pouvant être utilisé plus tard.

def afficheTextuelCreation(dicoJeu):
    """Récupère les coordonnées d'entrée, de sortie, et de structure du labyrinthe via un dictionnaire reçu en argument.
    Créé une copie en profondeur de la liste de structure du labyrinthe, et la modifie pour la convertir en format (X,#,.,x).
    Affiche textuellement ce labyrinthe textuel dans la console, et renvoie la liste modifiée sous forme de liste de chaine de caractères."""
    lab=dicoJeu["Laby"]
    entree=dicoJeu["Entrée"]                            #Récupération des coordonnées d'entrée, de sortie, et de la structure du labyrinthe depuis le dico passé en argument
    sortie=dicoJeu["Sortie"]
    j=0
    laby=copy.deepcopy(lab)                             #Création d'une copie en profondeur de notre labyrinthe, puisque l'on va modifier directement cette copie
    for elem in laby:
        i=0
        while i<len(elem):
            if i==entree[1] and j==entree[0]:           #Modification de la liste copie : les # pour les murs, . pour les passages, X pour la sortie et x pour l'entrée
                elem[i]="x"
            elif i==sortie[1] and j==sortie[0]:
                elem[i]="X"
            if elem[i]==1:
                elem[i]="#"
            elif elem[i]==0:
                elem[i]="."
            i+=1
        j+=1
    liste_retour=[]
    for elem in laby:                                   #Stockage de chaque 'ligne' de notre labyrinthe sous forme de chaine de caractère. Chaque chaine-ligne est stochée dans une liste qui sera retourné
        chn=""
        for carac in elem:
            chn=chn+carac
        liste_retour.append(chn)
    print()
    print("Affichage Textuel du labyrinthe :")
    print()
    for elem in laby:                                   #Affichage du labyrinthe sous forme textuelle dans la console. 
        for colonne in elem:
            print(colonne, end="")
        print()
    return liste_retour

def suite():
    """Appellée quand l'utilisateur à terminé de définir son labyrinthe. Affiche textuellement ce labyrinthe dans la console.
    Créé un fichier .laby contenant les informations du labyrinthe dans le dossier où est enregistré ce fichier.
    Ce fichier .laby est fonctionel et peut être utlisée via le programme python principal 'Pojet_laby'."""
    turtle.bye()                                        #Fermeture de la fenêtre turtle
    i=0
    dico={}
    dico["Sortie"]=liste_tot[-1]                        #Création du dictionnaire après extraction des coordonnées d'entrée, de sortie, et des listes de 
    dico["Entrée"]=liste_tot[-2]                        #structures du labyrinthe depuis la liste_tot
    liste_lab=[]
    while i<len(liste_tot)-2:
        liste_lab.append(liste_tot[i])
        i+=1
    dico["Laby"]=liste_lab
    liste_retour=afficheTextuelCreation(dico)           #Appel de la fonction AfficheTextuel. Tracage du labyrinthe textuellement dans la console et 
    print()                                             #récupération de la liste de chaines de caractère de notre labyrinthe
    nom=input("Nom de votre labyrinthe :")             
    nom=nom+".laby"                                     #Ajout de l'extention '.laby' à la fin du nom du fichier. Création du fichier 
    file=open(nom,'w')
    for elem in liste_retour:                           #Stockage de chaque ligne de notre labyrinthe dans le fichier .laby
        file.write(elem+"\n")
    file.close()
    print("Fichier bien enregistré ! Vous pouvez maintenant l'utiliser comme bon vous semble.")
    file2=open('Liste_laby.txt','r')                    
    text=file2.read()                                   #Lecture du fichier Liste_Laby. Récupération de la liste des labyrinthes déjà existants (par défaut, laby0 & laby1)
    file2.close()
    file3=open('Liste_laby.txt','w')                    #Ajout du nom du fichier venant d'être créé à la liste déjà existante des labyrinthes. 
    file3.write(text+"\n"+nom)
    file3.close()                                       #Une fois la mise à jour de la liste des labyrinthes effectuée, on peut fermer le fichier
    return None                                         #Cette liste est accessible depuis le fichier Projet_laby.py, et donc peut être lue quand le joueur veut changer de labyrinthe 

#Programme principal

liste_tot=[]                                            #Création des listes vides qui seront modifiées et lues par les fonctions ne pouvant prendre d'arguments 
var_ligne=[]
var_col=[]
creerLaby()                                             #Appel de la fonction creerLaby()



