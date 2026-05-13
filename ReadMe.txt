CARPENTIER RODRIGUE - MEDINA PIERRE

[INF-101] - Projet Laby

Partie 1 : Exportation et Affichage de Labyrinthe :
- L'Affichage Textuel et Graphique est automatique et complétement paramétrable. Le joueur est libre de choisir coordonnées de départ, nom du labyrinthe et épaisseur des murs
- Toutes les cases spécifiques ont un code couleur. Ce code couleur est affiché dans la console.

Partie 2 - Exploration manuelle : 
-Nous avons veillés, lors de l'exploration manuelle par le joueur du labyrinthe, à empêcher la tortue de traverses les murs, d'une part, mais aussi de sortir par l'entrée du labyrinthes, ou par n'importe quel 'trou' dans le mur qui n'est pas défini comme la sortie (comme dans le laby0).
-Si la tortue essaie de forcer le passage, elle rougit, et un message d'erreur apparaît dans la console.
-Lorsque le joueur enmene la tortue sur des cases spéciales, celle-ci change de couleur (impasse, carrefour, entrée, sortie)
-Lorsque le joueur est victorieux, et trouve la sortie, il reçoit un message de félicitations dans la console. On l'invite ensuite à appuyer sur le bouton 'x', qui ferme automatiquement la fenêtre (cela nous a semblé une bonne idée de créer un bouton spécifique pour la fermeture de la fenêtre, pour une meilleure immersion dans un 'vrai' jeux vidéo)

Partie 3 - Exploration automatique :
-Nous sommes passés par plusieurs idées d'algorithme d'exploration avant d'en trouver deux satisfisant. Notre cheminement est détaille dans la partie suivante (extension - Un meilleur algorithme d'exploration)
- Nous offrons la possibilité au joueur de faire recommencer l'exploration à la tortue, mais cette fois alors que la tortue a déjà mémorisé le chemin depuis sa précedente exploration. Son aventure est ainsi beaucoup plus rapide. Toutefois, ce n'est pas toujours le chemin le plus court, c'est pourquoi nous avons imaginé un meilleur algorithme.

Partie 4 : Choix des mini-jeux / extensions :  

a) Première extension : Interface automatique : 
Au fur et à mesure de la création de toutes les fonctions, la création d'une interface automatique nous est apparue comme une évidence. En effet, si le joueur (ou même le programmeur !) cherche à tester une fonction/un mini-jeux en particulier, il est bien plus pratique de pouvoir revenir à un menu global, plutot que de commenter / décommenter le code. 
De plus, pour une meilleure prise en main, chacun des choix du joueur dans le menu est filtré jusqu'à renvoyer un choix reconnu par le programme. 
Le joueur est libre de recommencer autant de fois qu'il le désire chacun des mini-jeux, à l'exception de l'exploration automatique. 
Nous avons veillé à intégrer un message de mise en garde concernant ce dernier element, et nous conseillons aux joueurs de garder ce mini-jeux pour la fin de l'aventure.
Enfin, pour plusieurs mini-jeux, un grand nombre de statistiques sont affichées dans la console. 

b) Second extension : Un meilleur algorithme d'exploration :
Dans un premier temps, lorsqu'il nous a fallu imaginer un algorithme d'exploration de labyrinthe 'automatique', nous avons pensé à un algorithme qui garderait en mémoire tous les chemins explorés, et ferait en sorte de ne pas revenir sur ses pas en catégorisant les chemins derrière lui comme des murs. Cependant, cet algorithme était ardu, difficile à mettre en place et surtout, il ne serait pas capable de résoudre tous les labyrinthes (notamment ceux avec des boucles). 
Nous avons alors eu une autre idée. Et si, comme un vrai 'humain' perdu dans un labyrinthe, la tortue 'collait' sa main sur le mur de gache, et suivait ce mur de gauche jusqu'à trouver une sortie ? Ainsi, même si le cheminement de la tortue pouvait être long, nous étions certains de trouver une sortie. Et, effectivement, une fois que nous avons terminé cet algo, cette méthode foctionnait parfaitement. 
Mais nous n'en avions pas assez. Cette méthode, bien qu'efficace, était trop longue, surtout pour les grands labyrinthes. Nous avons alors imaginés un deuxième algorithme d'exploration automatique, inspiré de la méthode des graphes (les maths nous ont bien aidés). Ainsi, quelque soit le labyrinthe, cet algo rejoint la sortie avec systématiquement le plus court chemin. En comparant le temps d'exploration avec le précedent algo, nous nous sommes rendu compte que l'on divisait le temps d'exploration par 2,3,4... 

c) Troisième extension : Une course de tortue : 
Nous nous sommes ensuite lancés le défi de créer une course de tortues. Pour cela, nous avons choisis d'utiliser le premier algorithme d'exploration automatique, celui 'à l'aveugle'. En effet, puisque le second algo d'exploration emprunte toujours le plus court chemin, une course n'a pas grand sens. 
Ainsi, nous avons créé une deuxième tortue exploratrice, indianaJones. Celle-ci explore le labyrinthe, mais de la sortie vers l'entrée. Nous pouvons ainsi comparer le temps d'exploration de la tortue 'régulière' et d'indianaJones, et en déduire une gagnante. 
Nous nous sommes ainsi rendu compte que, avec cet algo d'exploration, la gagnante n'est pas systématiquement la même. Cela dépends en fait de la structure du labyrinthe. 

d) Quatrième extension : Génération de labyrinthes : 
Dans le dossier .zip se trouve un fichier .py nommé 'CreationDeLabyrinthe'. Encore une fois, tout est guidé. Les consignes sont affichés dans la console, le joueur peut créer son propre labyrinthe, comme il le désire.
Une fois le design terminé, le labyrinthe est affiché textuellement dans la console.
Mais surtout, un fichier .laby est automatiquement créé, porteur des informations du labyrinthe nouvellement créé. Ce fichier .laby peut ensuite être utilisé depuis le fichier principal 'projetLaby' avec toutes les fonctionalités disponibles.
Enfin, lorsqu'un fichier est créé par le joueur, son nom est automatiquement ajouté au fichier .txt 'liste_Laby' (présent dans le fichier.zip). Ainsi, lorsque l'utilisateur souhaitera choisir son labyrinthe dans le fichier .py principal, il verra apparaître la liste de tous les labyrinthes disponibles, y compris ceux qu'il a créé.
Nous avons déjà implémenté un 'laby3' et un 'laby2' pour laisser + de choix au joueur.

Bonne aventure !
