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
background_loinY = 0.0
background_prochY = 0.0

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
background_loin = pygame.transform.scale(bgLoinImage, (largeur, hauteur))
bgProcheImage = pygame.image.load(os.path.join(FileImages, 'background_proche.png'))
background_proche = pygame.transform.scale(bgProcheImage, (largeur, hauteur))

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


# Fonts
font = 'comicsans'
txt_titre = pygame.font.SysFont(font, 34)
txt_score = pygame.font.SysFont(font, 22)
txt_vitesse = pygame.font.SysFont(font, 20)
txt_info = pygame.font.SysFont(font, 18)
txt_petit = pygame.font.SysFont(font, 15)
txt_bouton = pygame.font.SysFont(font, 22)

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

musique_chargee = False
chemin_musique = os.path.join(FileSons, 'musique_fond.wav')
if os.path.exists(chemin_musique):
    pygame.mixer.music.load(chemin_musique)
    pygame.mixer.music.set_volume(0.4)
    musique_chargee = True
    
# Paramètres des boutons
btn_valider = pygame.Rect(140, 535, 145, 50)
btn_quitter_saisie = pygame.Rect(315, 535, 145, 50)
btnJouerRect = pygame.Rect(115, 555, 170, 55)
btnQuitterRect = pygame.Rect(315, 555, 170, 55)




# Fenetre initiale
fenetre = pygame.display.set_mode((largeur, hauteur))
pygame.display.set_caption("Mon Space Invader")
fenetre.fill(noir)

if etat_jeu == "jeu":
        vitesseFond = obstacleSpeed
elif (etat_jeu == "pause") or (etat_jeu == "collision"):
        vitesseFond = 0
else:
        vitesseFond = initialSpeed

    # Couche lointaine (plus lente) et couche proche (même vitesse que les obstacles)
background_loinY += vitesseFond * 0.4
if background_loinY >= hauteur:
        background_loinY -= hauteur

background_prochY += vitesseFond
if background_prochY >= hauteur:
        background_prochY -= hauteur

fenetre.blit(background_loin, (0, int(background_loinY))) 
fenetre.blit(background_loin, (0, int(background_loinY) - hauteur))
fenetre.blit(background_proche, (0, int(background_prochY)))
fenetre.blit(background_proche, (0, int(background_prochY) - hauteur))




if (etat_jeu == "saisie_pseudo") or (etat_jeu == "saisie_date"):
        pygame.draw.rect(fenetre, blanc, (40, 220, largeur - 80, 420)) #Fond blanc
        pygame.draw.rect(fenetre, noir, (40, 220, largeur - 80, 420), 4) #Bordure bleue

        titre = txt_titre.render("Mon Space Invader", 1, bleu) # Titre du jeu
        fenetre.blit(titre, (largeur // 2 - titre.get_width() // 2, 245)) # Positionnement du titre (tu peux le deplacer stv)

        if etat_jeu == "saisie_pseudo":
            txt_prompt = "Entrez votre pseudo (min. 3 caractères) :"
        else:
            txt_prompt = f"Bonjour {pseudo} ! Date de naissance (jj/mm/aaaa) :"

        prompt_surface = txt_petit.render(txt_prompt, 1, noir) 
        fenetre.blit(prompt_surface, (largeur // 2 - prompt_surface.get_width() // 2, 320))

        # Zone de saisie
        pygame.draw.rect(fenetre, gris, (100, 365, 400, 50)) 
        pygame.draw.rect(fenetre, noir, (100, 365, 400, 50), 2)
        texte_surface = txt_score.render(saisie_texte, 1, noir)
        fenetre.blit(texte_surface, (115, 375))

        # Message d'erreur bienveillant
        if msg_erreur != "":
            erreur_surface = txt_petit.render(msg_erreur, 1, rouge)
            fenetre.blit(erreur_surface, (largeur // 2 - erreur_surface.get_width() // 2, 435))

        aide_surface = txt_petit.render("Appuyez sur Entrée ou cliquez sur Valider", 1, noir)
        fenetre.blit(aide_surface, (largeur // 2 - aide_surface.get_width() // 2, 480))

        # Boutons Valider et Quitter
        pygame.draw.rect(fenetre, vert, btn_valider)
        pygame.draw.rect(fenetre, rouge, btn_quitter_saisie)
        txt_valider = txt_bouton.render("Valider", 1, blanc)
        txt_quitter = txt_bouton.render("Quitter", 1, blanc)
        fenetre.blit(txt_valider, (btn_valider.x + (btn_valider.width - txt_valider.get_width()) // 2, btn_valider.y + 10))
        fenetre.blit(txt_quitter, (btn_quitter_saisie.x + (btn_quitter_saisie.width - txt_quitter.get_width()) // 2, btn_quitter_saisie.y + 10))

        pygame.display.update()
        pygame.time.Clock().tick(60)
        





# boucle principale du jeu

running = True
while running:

    # Gestion des événements
    for event in pygame.event.get():
        # Fermeture par la croix de la fenêtre
        if event.type == pygame.QUIT:
            running = False

        #les écrans de saisie 
        if (etat_jeu == "saisie_pseudo") or (etat_jeu == "saisie_date"):
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    running = False
                elif event.key == pygame.K_BACKSPACE:
                    if len(saisie_texte) > 0:
                        saisie_texte = saisie_texte[0:len(saisie_texte) - 1]
                elif event.key == pygame.K_RETURN:
                    validerSaisie = True
                else:
                    if (len(event.unicode) == 1) and (event.unicode != "\r") and (event.unicode != "\n") and (event.unicode != "\t"):
                        if len(saisie_texte) < 20:
                            saisie_texte += event.unicode

            if event.type == pygame.MOUSEBUTTONDOWN:
                sourisX = event.pos[0]
                sourisY = event.pos[1]
                if (sourisX >= btn_valider.left) and (sourisX <= btn_valider.right) and (sourisY >= btn_valider.top) and (sourisY <= btn_valider.bottom):
                    validerSaisie = True
                if (sourisX >= btn_quitter_saisie.left) and (sourisX <= btn_quitter_saisie.right) and (sourisY >= btn_quitter_saisie.top) and (sourisY <= btn_quitter_saisie.bottom):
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
                # Pause
                if event.key == pygame.K_p:
                    etat_jeu = "pause"
                    if musique_chargee:
                        pygame.mixer.music.pause()
                        
                        
    
        # Evenement de saisie
        if valider_saisie:
                valider_saisie = False
        
                # 1) Validation du pseudo
                if etatJeu == "saisie_pseudo":
                    if len(saisie_texte) < 3:
                        messageErreur = "Votre pseudo doit contenir au moins 3 caractères."
                    elif not(saisie_texte[0].isalpha()):
                        messageErreur = "Votre pseudo doit commencer par une lettre."
                    else:
                        pseudo = saisie_texte
                        saisieTexte = ""
                        messageErreur = ""
                        etatJeu = "saisie_date"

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
                    if musique_chargee:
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