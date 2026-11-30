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






while running:
    # poll for events
    # pygame.QUIT event means the user clicked X to close your window
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # fill the screen with a color to wipe away anything from last frame
    fenetre.fill("black")
    fenetre.blit(player, player_rect)
    keys = pygame.key.get_pressed()
    if keys[pygame.K_FORWARD]:
       player_rect.y -= 300 * dt
    if keys[pygame.K_BACKWARD]:
        player_rect.y += 300 * dt
    if keys[pygame.K_LEFT]:
        player_rect.x -= 300 * dt
    if keys[pygame.K_RIGHT]:
        player_rect.x += 300 * dt

    # boundaries horizontal
    if player_rect.left < 0:
        player_rect.left = 0
    if player_rect.right > X:
        player_rect.right = X

    # 3. Add Boundaries (Vertical)
    if player_rect.top < 0:
        player_rect.top = 0
    if player_rect.bottom > Y:
        player_rect.bottom = Y

    

    # flip() the display to put your work on screen
    pygame.display.flip()

    # limits FPS to 60
    # dt is delta time in seconds since last frame, used for framerate-
    # independent physics.
    dt = clock.tick(60) / 1000

pygame.quit()