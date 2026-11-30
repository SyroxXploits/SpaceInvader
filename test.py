#########################
#***********************#
#** Mon Space Invader **#
#***********************#
#******* Classe ********#
#**** Nom Prénom 1 *****#
#**** Nom Prénom 2 *****#
#########################



# Imports
import pygame
import os
import random
from datetime import datetime
# Initialisation de Pygame
pygame.init()


# Dimensions de la fenêtre de jeu
largeur = 600
hauteur = 1000
alignBottom = 40
alignLeft = 15

# Création de la fenêtre de jeu
fenetre = pygame.display.set_mode((largeur, hauteur))
pygame.display.set_caption("Mon Space Invader")

pseudo = ""
age = 0
saisie_texte = ""
msg_erreur = ""
valider_saisie = False
lancer_partie = False
etat_jeu = "saisie_pseudo"

# Paramètres de vitesse
initialSpeed = 5
obstacleSpeed = initialSpeed
vaisseauSpeed = 6
tirSpeed = 12

# Paramètres du vaisseau
vaisseauWidth = 50
vaisseauHeight = 65
vaisseauRefX = (largeur - vaisseauWidth) // 2
vaisseauRefY = hauteur - alignBottom - vaisseauHeight

# Paramètres du fond 
backgroundLoinY = 0.0
backgroundProcheY = 0.0

# Paramètres des obstacles
obstacleNombre = 4
obstacleWidth = 65
obstacleHeight = 65
obstacleSpace = (hauteur + obstacleHeight) // obstacleNombre
margeBord = 70             # Passage garanti à gauche et à droite pour le vaisseau
ouvertureInitiale = 170    # Ouverture initiale entre les deux obstacles d'une paire
ouvertureActuelle = ouvertureInitiale
ouvertureMinAbsolue = 95   # Ouverture minimale pour que le jeu reste jouable

# Paramètres des items
itemWidth = 36
itemHeight = 36
itemActif = False
itemY = 0.0
itemRect = pygame.Rect(0, -itemHeight, itemWidth, itemHeight)

# Paramètres des tirs
tirWidth = 8
tirHeight = 22
tirsRect = []
tirCooldown = 0

# Compteurs 
countGame = 0
countScore = 0
highScore = 0
countItems = 0
countDetruits = 0
historiqueScores = []

# Variables d'animation
animVaisseauIndex = 0
animVaisseauCompteur = 0
explosionIndex = 0
explosionCompteur = 0
explosionSize = 90
explosionsObsX = []
explosionsObsY = []
explosionsObsIndex = []
explosionsObsCompteur = []
sonVolCooldown = 0

# Chemins d'accès aux dossiers
FileImages = "images"
FileSons = "sons"
fichierRecord = "best_score.txt"

# Chargement des images de fond
bgLoinImage = pygame.image.load(os.path.join(FileImages, 'background_loin.png'))
backgroundLoin = pygame.transform.scale(bgLoinImage, (largeur, hauteur))
bgProcheImage = pygame.image.load(os.path.join(FileImages, 'background_proche.png'))
backgroundProche = pygame.transform.scale(bgProcheImage, (largeur, hauteur))

# Sprites animés du vaisseau 
nomsSpritesVaisseau = ['vaisseau_1.png', 'vaisseau_2.png', 'vaisseau_3.png']
vaisseauCentreSprites = []
vaisseauGaucheSprites = []
vaisseauDroiteSprites = []

for i in nomsSpritesVaisseau:
    imgChargee = pygame.image.load(os.path.join(FileImages, i))
    imgRedim = pygame.transform.scale(imgChargee, (vaisseauWidth, vaisseauHeight))
    vaisseauCentreSprites.append(imgRedim)
    vaisseauGaucheSprites.append(pygame.transform.rotate(imgRedim, 15))
    vaisseauDroiteSprites.append(pygame.transform.rotate(imgRedim, -15))
vaisseauRect = pygame.Rect(vaisseauRefX, vaisseauRefY, vaisseauWidth, vaisseauHeight)

# Sprites d'animation de collision
nomsSpritesExplosion = ['explosion_1.png', 'explosion_2.png', 'explosion_3.png']
explosionSprites = []
for i in nomsSpritesExplosion:
    imgChargee = pygame.image.load(os.path.join(FileImages, i))
    imgRedim = pygame.transform.scale(imgChargee, (explosionSize, explosionSize))
    explosionSprites.append(imgRedim)

# Sprites des obstacles
nomsSpritesObstacles = ['obstacle_1.png', 'obstacle_2.png', 'obstacle_3.png']
obstacleSprites = []
for i in nomsSpritesObstacles:
    imgChargee = pygame.image.load(os.path.join(FileImages, i))
    imgRedim = pygame.transform.scale(imgChargee, (obstacleWidth, obstacleHeight))
    obstacleSprites.append(imgRedim)

# Image de l'item à récolter
itemImage = pygame.image.load(os.path.join(FileImages, 'item.png'))
itemSprite = pygame.transform.scale(itemImage, (itemWidth, itemHeight))

# Paramètres de couleurs (RVB)
blanc = (255, 255, 255)
noir = (0, 0, 0)
rouge = (255, 0, 0)
vert = (0, 180, 0)
bleu = (0, 100, 220)
jaune = (255, 255, 0)
cyan = (0, 255, 255)
orange = (255, 192, 0)
gris = (220, 220, 220)

# Paramètres de sons

sonVolCharge = False
cheminSonVol = os.path.join(FileSons, 'son_vol.wav')
if os.path.exists(cheminSonVol):
    sonVol = pygame.mixer.Sound(cheminSonVol)
    sonVol.set_volume(0.35)
    sonVolCharge = True

sonCollisionCharge = False
cheminSonCollision = os.path.join(FileSons, 'son_collision.wav')
if os.path.exists(cheminSonCollision):
    sonCollision = pygame.mixer.Sound(cheminSonCollision)
    sonCollision.set_volume(0.6)
    sonCollisionCharge = True

sonTirCharge = False
cheminSonTir = os.path.join(FileSons, 'son_tir.wav')
if os.path.exists(cheminSonTir):
    sonTir = pygame.mixer.Sound(cheminSonTir)
    sonTir.set_volume(0.4)
    sonTirCharge = True

sonItemCharge = False
cheminSonItem = os.path.join(FileSons, 'son_item.wav')
if os.path.exists(cheminSonItem):
    sonItem = pygame.mixer.Sound(cheminSonItem)
    sonItem.set_volume(0.5)
    sonItemCharge = True

musiqueChargee = False
cheminMusique = os.path.join(FileSons, 'musique_fond.wav')
if os.path.exists(cheminMusique):
    pygame.mixer.music.load(cheminMusique)
    pygame.mixer.music.set_volume(0.4)
    musiqueChargee = True
    
# Paramètres des boutons
btnValiderRect = pygame.Rect(140, 535, 145, 50)
btnQuitterSaisieRect = pygame.Rect(315, 535, 145, 50)
btnJouerRect = pygame.Rect(115, 555, 170, 55)
btnQuitterRect = pygame.Rect(315, 555, 170, 55)


# boucle principale du jeu

running = True
while running:

    #--- Gestion des événements ---#
    for event in pygame.event.get():
        # Fermeture par la croix de la fenêtre
        if event.type == pygame.QUIT:
            running = False

        # Événements sur les écrans de saisie (pseudo puis date)
        if (etat_jeu == "saisie_pseudo") or (etat_jeu == "saisie_date"):
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    running = False
                elif event.key == pygame.K_BACKSPACE:
                    if len(saisieTexte) > 0:
                        saisieTexte = saisieTexte[0:len(saisieTexte) - 1]
                elif event.key == pygame.K_RETURN:
                    validerSaisie = True
                else:
                    if (len(event.unicode) == 1) and (event.unicode != "\r") and (event.unicode != "\n") and (event.unicode != "\t"):
                        if len(saisieTexte) < 20:
                            saisieTexte += event.unicode

            if event.type == pygame.MOUSEBUTTONDOWN:
                sourisX = event.pos[0]
                sourisY = event.pos[1]
                if (sourisX >= btnValiderRect.left) and (sourisX <= btnValiderRect.right) and (sourisY >= btnValiderRect.top) and (sourisY <= btnValiderRect.bottom):
                    validerSaisie = True
                if (sourisX >= btnQuitterSaisieRect.left) and (sourisX <= btnQuitterSaisieRect.right) and (sourisY >= btnQuitterSaisieRect.top) and (sourisY <= btnQuitterSaisieRect.bottom):
                    running = False

        # Événements sur l'écran d'attente
        elif etat_jeu == "attente":
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    running = False
                if event.key == pygame.K_SPACE:
                    lancerPartie = True

            if event.type == pygame.MOUSEBUTTONDOWN:
                sourisX = event.pos[0]
                sourisY = event.pos[1]
                if (sourisX >= btnJouerRect.left) and (sourisX <= btnJouerRect.right) and (sourisY >= btnJouerRect.top) and (sourisY <= btnJouerRect.bottom):
                    lancerPartie = True
                if (sourisX >= btnQuitterRect.left) and (sourisX <= btnQuitterRect.right) and (sourisY >= btnQuitterRect.top) and (sourisY <= btnQuitterRect.bottom):
                    running = False

        # Événements pendant la partie
        elif etat_jeu == "jeu":
            if event.type == pygame.KEYDOWN:
                # Pause (Bonus 2)
                if event.key == pygame.K_p:
                    etat_jeu = "pause"
                    if musiqueChargee:
                        pygame.mixer.music.pause()

                # Tir laser 
                if ((event.key == pygame.K_SPACE) or (event.key == pygame.K_UP)) and (tirCooldown == 0):
                    nouveauTir = pygame.Rect(vaisseauRect.x + vaisseauWidth // 2 - tirWidth // 2, vaisseauRect.top - tirHeight, tirWidth, tirHeight)
                    tirsRect.append(nouveauTir)
                    tirCooldown = 12
                    if sonTirCharge:
                        sonTir.play()

        # Événements pendant la pause
        elif etat_jeu == "pause":
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_p:
                    etat_jeu = "jeu"
                    if musiqueChargee:
                        pygame.mixer.music.unpause()
                if event.key == pygame.K_ESCAPE:
                    running = False
    pygame.time.Clock().tick(60)

    # flip() the display to put your work on screen
    pygame.display.flip()

    # limits FPS to 60
    # dt is delta time in seconds since last frame, used for framerate-
    # independent physics.
    continue
pygame.quit()
#salut