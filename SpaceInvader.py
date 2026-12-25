#########################
#***********************#
#** Mon Space Invader **#
#***********************#
#******* Classe ********#
#**** Nom Prénom 1 ****#
#**** Nom Prénom 2 ****#
#########################

#---------------------------------------------------#
#------------ Zone des initialisations -------------#
#---------------------------------------------------#

#--- Imports ---#
## Import du module Pygame
import pygame

## Import du module os, pour gérer les chemins des fichiers
import os

## Import du module aléatoire
import random

## Import du module datetime, pour avoir l'année actuelle
from datetime import datetime

## Initialisation de tous les modules Pygame
pygame.init()


#--- Demande des infos utilisateur ---#
# Le pseudo et l'année sont demandés séparément
pseudoOk = False
anneeOk = False

while not(pseudoOk) :
    pseudo = input("Entrez votre pseudo : ")
    if len(pseudo) < 3 :
        print("Votre pseudo doit contenir au moins 3 caractères.")
    elif not(pseudo[0].isalpha()) :
        print("Votre pseudo doit commencer par une lettre.")
    else :
        pseudoOk = True

while not(anneeOk) :
    try :
        anneeNaissance = int(input("Entrez votre année de naissance : "))
        anneeActuelle = datetime.now().year
        age = anneeActuelle - anneeNaissance
        if 5 <= age <= 120 :
            anneeOk = True
        else :
            print("Vous devez avoir entre 5 et 120 ans pour jouer.")
    except ValueError :
        print("L'année de naissance doit être un nombre entier.")

# Vitesse de départ selon l'âge du joueur
if age <= 6 :
    initialSpeed = 1
elif age <= 8 :
    initialSpeed = 2
elif age <= 10 :
    initialSpeed = 3
elif age <= 12 :
    initialSpeed = 4
else :
    initialSpeed = 5

print(f"Bonjour {pseudo} ! Vous avez {age} ans, votre vitesse de départ est {initialSpeed}.")


#--- Initialisation des paramètres ---#

# Gestion du jeu
gameOn = False              ## False : jeu à l'arrêt / True : jeu en cours
explosion = False           ## True : animation de l'explosion en cours
# Chemin d'accès et noms dossier
FileImages = "images"       ## Nom du dossier contenant les images
# Dimensions de la fenêtre de jeu
largeur = 600               ## Largeur (en pixels) de la fenêtre de jeu
hauteur = 1000              ## hauteur (en pixels) de la fenêtre de jeu
alignBottom = 60            ## Distance entre le vaisseau et le bas de la fenêtre
# Paramètres de couleurs
blanc = (255, 255, 255)     ## Code RVB du blanc
noir = (0, 0, 0)            ## Code RVB du noir
jaune = (255, 255, 0)       ## Code RVB du jaune
# Vitesse de jeu
obstacleSpeed = initialSpeed   ## Vitesse des obstacles
vaisseauSpeed = 6              ## Vitesse de déplacement du vaisseau
# Vaisseau
vaisseauWidth = 70          ## Largeur du vaisseau
vaisseauHeight = 92         ## Hauteur du vaisseau
vaisseauRefY = hauteur - alignBottom - vaisseauHeight  ## Ligne de référence du vaisseau
# Arrière-plan
backgroundY = 0             ## Ordonnée de départ de l'arrière plan
backgroundLoinY = 0         ## Ordonnée de départ de l'arrière plan du fond
# Obstacles
paireNombre = 4             ## Nombre de paires d'obstacles
obstacleWidth = 110         ## Largeur des obstacles
obstacleHeight = 108        ## Hauteur des obstacles
ouverture = 120             ## Ouverture minimum pour laisser passer le vaisseau
paireSpace = (hauteur + obstacleHeight)//paireNombre   ## Espacement vertical des paires
# Items
itemWidth = 45              ## Largeur de l'item
itemHeight = 45             ## Hauteur de l'item
itemActif = False           ## True : un item est affiché
# Compteurs
countGame = 0               ## Compteur de manches
countScore = 0              ## Compteur du score
highScore = 0               ## Meilleur score
countItems = 0              ## Compteur d'items ramassés
# Animation
animationCompteur = 0       ## Compteur pour changer d'image du vaisseau
explosionCompteur = 0       ## Compteur pour l'animation de l'explosion
# Paramètres de texte
affichageFont = 'comicsans'   ## Police d'affichage
affichageSize = 30            ## Taille des affichages
SpeedTextStyle = pygame.font.SysFont(affichageFont, affichageSize - 5)    ## Style d'affichage de la vitesse
ScoreTextStyle = pygame.font.SysFont(affichageFont, affichageSize)         ## Style d'affichage du score
gameOnTextStyle = pygame.font.SysFont(affichageFont, affichageSize + 10)   ## Style d'affichage des messages

#---------------------------------------------------------#
#------------- Création de la fenêtre de jeu -------------#
#---------------------------------------------------------#

fenetre = pygame.display.set_mode((largeur, hauteur))
pygame.display.set_caption("Mon Space Invader")

#------------------------------------------------#
#------------ Paramètres des images -------------#
#------------------------------------------------#

#--- Vaisseau ---#
vaisseauImage1 = pygame.image.load(os.path.join(FileImages, 'vaisseau_1.png'))
vaisseauImage2 = pygame.image.load(os.path.join(FileImages, 'vaisseau_2.png'))
vaisseauImage3 = pygame.image.load(os.path.join(FileImages, 'vaisseau_3.png'))
vaisseau1 = pygame.transform.scale(vaisseauImage1, (vaisseauWidth, vaisseauHeight))
vaisseau2 = pygame.transform.scale(vaisseauImage2, (vaisseauWidth, vaisseauHeight))
vaisseau3 = pygame.transform.scale(vaisseauImage3, (vaisseauWidth, vaisseauHeight))
## Liste des images du vaisseau pour l'animation
vaisseaux = [vaisseau1, vaisseau2, vaisseau3]
vaisseauRect = pygame.Rect((largeur - vaisseauWidth)//2, vaisseauRefY, vaisseauWidth, vaisseauHeight)

#--- Explosion ---#
explosionImage1 = pygame.image.load(os.path.join(FileImages, 'explosion_1.png'))
explosionImage2 = pygame.image.load(os.path.join(FileImages, 'explosion_2.png'))
explosionImage3 = pygame.image.load(os.path.join(FileImages, 'explosion_3.png'))
explosion1 = pygame.transform.scale(explosionImage1, (vaisseauWidth + 30, vaisseauWidth + 30))
explosion2 = pygame.transform.scale(explosionImage2, (vaisseauWidth + 30, vaisseauWidth + 30))
explosion3 = pygame.transform.scale(explosionImage3, (vaisseauWidth + 30, vaisseauWidth + 30))
explosions = [explosion1, explosion2, explosion3]

#--- arrière plan ---#
backgroundLoinImage = pygame.image.load(os.path.join(FileImages, 'background_loin.png'))
backgroundLoin = pygame.transform.scale(backgroundLoinImage, (largeur, hauteur))
backgroundProcheImage = pygame.image.load(os.path.join(FileImages, 'background_proche.png'))
backgroundProche = pygame.transform.scale(backgroundProcheImage, (largeur, hauteur))

#--- Images des obstacles ---#
obstacleGaucheImage = pygame.image.load(os.path.join(FileImages, 'obstacle_1.png'))
obstacleGauche = pygame.transform.scale(obstacleGaucheImage, (obstacleWidth, obstacleHeight))
obstacleDroiteImage = pygame.image.load(os.path.join(FileImages, 'obstacle_2.png'))
obstacleDroite = pygame.transform.scale(obstacleDroiteImage, (obstacleWidth, obstacleHeight))

## Stocke les obstacles dans deux listes (gauche et droite)
obstaclesGaucheRect = []
obstaclesDroiteRect = []
for i in range(paireNombre) :
    # Position de l'obstacle de gauche : il reste de la place à gauche et pour l'ouverture
    xGauche = random.randint(ouverture, largeur - 2 * obstacleWidth - 2 * ouverture)
    # Position de l'obstacle de droite : après l'ouverture et avant le bord droit
    xDroite = random.randint(xGauche + obstacleWidth + ouverture, largeur - obstacleWidth - ouverture)
    yPaire = -obstacleHeight - paireSpace * i     ## Les paires commencent au-dessus de la fenêtre
    obstaclesGaucheRect.append(pygame.Rect(xGauche, yPaire, obstacleWidth, obstacleHeight))
    obstaclesDroiteRect.append(pygame.Rect(xDroite, yPaire, obstacleWidth, obstacleHeight))

#--- Item ---#
itemImage = pygame.image.load(os.path.join(FileImages, 'item.png'))
item = pygame.transform.scale(itemImage, (itemWidth, itemHeight))
itemRect = pygame.Rect(0, -itemHeight, itemWidth, itemHeight)

#---------------------------------------------#
#------------- Boucle principale -------------#
#---------------------------------------------#

running = True

while running :
    #--------------------------------------------------#
    #------------- Gestion des événements -------------#
    #--------------------------------------------------#

    for event in pygame.event.get() :
        if event.type == pygame.QUIT :
            running = False

        # Vérifie si des touches sont enfoncées et que le jeu ne tourne pas
        if event.type == pygame.KEYDOWN and not(gameOn) and not(explosion) :

            # Quitte le jeu avec la touche escape sur l'écran d'attente / relance
            if event.key == pygame.K_ESCAPE :
                running = False

            # Lance le jeu avec la barre d'espace
            if event.key == pygame.K_SPACE :

                #--- Lance la partie ---#
                gameOn = True

                #--- réinitialise les paramètres de début de partie ---#
                # Vitesse
                obstacleSpeed = initialSpeed

                # Scores
                countScore = 0
                countItems = 0

                # Repositionnement du vaisseau au centre
                vaisseauRect.x = (largeur - vaisseauWidth)//2
                vaisseauRect.y = vaisseauRefY

                # Item
                itemActif = False

                # Repositionne les obstacles en début de partie
                for i in range(paireNombre) :
                    xGauche = random.randint(ouverture, largeur - 2 * obstacleWidth - 2 * ouverture)
                    xDroite = random.randint(xGauche + obstacleWidth + ouverture, largeur - obstacleWidth - ouverture)
                    obstaclesGaucheRect[i].x = xGauche
                    obstaclesDroiteRect[i].x = xDroite
                    obstaclesGaucheRect[i].y = -obstacleHeight - paireSpace * i
                    obstaclesDroiteRect[i].y = -obstacleHeight - paireSpace * i

    #-------------------------------------------#
    #------------- Gestion du Fond -------------#
    #-------------------------------------------#

    # Mise à jour de l'affichage
    fenetre.fill(noir)

    # Déplacer le fond vers le bas seulement pendant la partie
    if gameOn :
        backgroundLoinY += obstacleSpeed / 2     ## Le fond lointain défile moins vite
        backgroundY += obstacleSpeed

    # Réinitialiser la position du fond quand la première image est sortie en bas
    if backgroundLoinY >= hauteur :
        backgroundLoinY = 0
    if backgroundY >= hauteur :
        backgroundY = 0

    # Dessiner deux images de fond pour créer l'effet de défilement
    fenetre.blit(backgroundLoin, (0, backgroundLoinY))
    fenetre.blit(backgroundLoin, (0, backgroundLoinY - hauteur))
    fenetre.blit(backgroundProche, (0, backgroundY))
    fenetre.blit(backgroundProche, (0, backgroundY - hauteur))

    #---------------------------------------------#
    #------------- Ecran de contrôle -------------#
    #---------------------------------------------#

    # Ecran d'attente
    if gameOn == False and explosion == False :
        gamePlay = gameOnTextStyle.render("Appuyez sur espace pour démarrer le jeu", 1, blanc)
        fenetre.blit(gamePlay, (largeur // 2 - gamePlay.get_width()//2, 350))

        ## Ecran de relance (s'additionne à l'écran d'attente)
        if countGame >= 1 :
            # Message selon le score
            if countScore == 0 :
                message = f"{pseudo}, c'est une catastrophe !"
            elif countScore <= 3 :
                message = f"{pseudo}, vous pouvez mieux faire !"
            elif countScore <= 8 :
                message = f"Pas mal {pseudo}, continuez comme ça !"
            else :
                message = f"Bravo {pseudo}, quel beau score !"
            DisplayMessage = gameOnTextStyle.render(message, 1, jaune)
            DisplayScore = ScoreTextStyle.render(f"Score : {countScore}", 1, blanc)
            DisplayHighScore = ScoreTextStyle.render(f"High Score : {highScore}", 1, blanc)
            DisplayItems = ScoreTextStyle.render(f"Items : {countItems}", 1, blanc)
            fenetre.blit(DisplayMessage, (largeur // 2 - DisplayMessage.get_width()//2, 430))
            fenetre.blit(DisplayScore, (largeur // 2 - DisplayScore.get_width()//2, 500))
            fenetre.blit(DisplayHighScore, (largeur // 2 - DisplayHighScore.get_width()//2, 550))
            fenetre.blit(DisplayItems, (largeur // 2 - DisplayItems.get_width()//2, 600))

        # Affichage du vaisseau sur l'écran d'attente
        fenetre.blit(vaisseaux[0], (vaisseauRect.x, vaisseauRect.y))

        # on reste dans cette partie-ci du code tant que le jeu n'est pas lancé
        pygame.display.update()
        pygame.time.Clock().tick(60)
        continue

    #-------------------------------------------------#
    #------------- Gestion des Obstacles -------------#
    #-------------------------------------------------#
    # Mouvement des obstacles
    for i in range(paireNombre) :

        # Déplacer les obstacles vers le bas
        if not(explosion) :
            obstaclesGaucheRect[i].y += obstacleSpeed
            obstaclesDroiteRect[i].y += obstacleSpeed

        # affichage des images des obstacles
        fenetre.blit(obstacleGauche, (obstaclesGaucheRect[i].x, obstaclesGaucheRect[i].y))
        fenetre.blit(obstacleDroite, (obstaclesDroiteRect[i].x, obstaclesDroiteRect[i].y))

        # Repositionner la paire quand elle sort de l'écran en bas
        if obstaclesGaucheRect[i].top > hauteur :
            xGauche = random.randint(ouverture, largeur - 2 * obstacleWidth - 2 * ouverture)
            xDroite = random.randint(xGauche + obstacleWidth + ouverture, largeur - obstacleWidth - ouverture)
            obstaclesGaucheRect[i].x = xGauche
            obstaclesDroiteRect[i].x = xDroite
            obstaclesGaucheRect[i].y -= paireSpace * paireNombre
            obstaclesDroiteRect[i].y = obstaclesGaucheRect[i].y

            # Les items apparaissent à partir de la troisième paire passée
            if countScore >= 3 and not(itemActif) and random.randint(1, 2) == 1 :
                itemActif = True
                # L'item est placé dans l'ouverture entre les deux obstacles
                itemRect.x = random.randint(xGauche + obstacleWidth, xDroite - itemWidth)
                itemRect.y = obstaclesGaucheRect[i].y + (obstacleHeight - itemHeight)//2

    #-----------------------------------------------#
    #------------- Gestion des items ---------------#
    #-----------------------------------------------#
    if itemActif :
        if not(explosion) :
            itemRect.y += obstacleSpeed
        fenetre.blit(item, (itemRect.x, itemRect.y))
        # L'item disparaît s'il sort en bas
        if itemRect.top > hauteur :
            itemActif = False

    #----------------------------------------------#
    #------------- Gestion du vaisseau ------------#
    #----------------------------------------------#
    # Animation du vaisseau : on change d'image toutes les 8 images
    animationCompteur += 1
    imageVaisseau = (animationCompteur // 8) % 3

    if not(explosion) :
        fenetre.blit(vaisseaux[imageVaisseau], (vaisseauRect.x, vaisseauRect.y))

        # Liste des touches enfoncées
        keys_pressed = pygame.key.get_pressed()
        if keys_pressed[pygame.K_LEFT] :
            vaisseauRect.x -= vaisseauSpeed
        if keys_pressed[pygame.K_RIGHT] :
            vaisseauRect.x += vaisseauSpeed

        # Bloquer le vaisseau aux bords de la fenêtre
        if vaisseauRect.x < 0 :
            vaisseauRect.x = 0
        if vaisseauRect.right > largeur :
            vaisseauRect.right = largeur

    #--------------------------------------------#
    #------------- Animation explosion ----------#
    #--------------------------------------------#
    if explosion :
        explosionCompteur += 1
        imageExplosion = explosionCompteur // 15
        if imageExplosion > 2 :
            imageExplosion = 2
        fenetre.blit(explosions[imageExplosion], (vaisseauRect.x - 15, vaisseauRect.y))
        # Fin de l'animation : on passe à l'écran de relance
        if explosionCompteur >= 45 :
            explosion = False
            gameOn = False

    #------------------------------------------------#
    #------------- Vaisseau - obstacles -------------#
    #------------------------------------------------#
    if gameOn and not(explosion) :
        for i in range(paireNombre) :

            # Collision vaisseau et obstacle
            if vaisseauRect.colliderect(obstaclesGaucheRect[i]) or vaisseauRect.colliderect(obstaclesDroiteRect[i]) :
                countGame += 1 # incrémente le nombre de parties jouées

                ## Calcul du High score
                if countScore > highScore :
                    highScore = countScore

                # Game Over en cas de collision : on lance l'explosion
                explosion = True
                explosionCompteur = 0

            # Augmentation du score quand la paire est passée sous le vaisseau
            if (obstaclesGaucheRect[i].top > vaisseauRect.bottom) and (obstaclesGaucheRect[i].top <= vaisseauRect.bottom + obstacleSpeed) :
                countScore += 1

                # La difficulté augmente à partir de la troisième paire passée
                if countScore >= 3 and countScore % 3 == 0 :
                    obstacleSpeed += 1

        # Item ramassé
        if itemActif and vaisseauRect.colliderect(itemRect) :
            countItems += 1
            itemActif = False

    #----------------------------------#
    #------------- Textes -------------#
    #----------------------------------#
    gameScore = ScoreTextStyle.render(f"Score : {countScore}", 1, blanc)
    fenetre.blit(gameScore, (20, 10))
    gameSpeed = SpeedTextStyle.render(f"Vitesse : {obstacleSpeed}", 1, blanc)
    fenetre.blit(gameSpeed, (20, 50))
    gameItems = SpeedTextStyle.render(f"Items : {countItems}", 1, blanc)
    fenetre.blit(gameItems, (20, 85))

    #----------------------------------------------------------#
    #------------- Rafraichissement de la fenêtre -------------#
    #----------------------------------------------------------#
    # Mise à jour de l'intégralité de la surface d'affichage
    pygame.display.flip()

    # Contrôle de la vitesse de la boucle (FPS)
    pygame.time.Clock().tick(60)

# Quitter Pygame proprement
pygame.quit()
