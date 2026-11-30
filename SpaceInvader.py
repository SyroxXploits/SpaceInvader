#########################
#***********************#
#** Mon Space Invader **#
#***********************#
#******* Classe ********#
#**** Nom Prénom 1 *****#
#**** Nom Prénom 2 *****#
#########################


#--------------------------------------------------#
#             Zone des initialisations             #
#--------------------------------------------------#

#--- Imports ---#
import pygame
import os
import random
from datetime import datetime

#--- Initialisation de Pygame ---#
pygame.init()

#--- Initialisation des paramètres généraux ---#
# Chemins d'accès aux dossiers
FileImages = "images"
FileSons = "sons"
fichierRecord = "best_score.txt"

# Dimensions fixes de la fenêtre de jeu (600 de large x 1000 de haut)
largeur = 600
hauteur = 1000
alignBottom = 40
alignLeft = 15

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

# États du jeu : "saisie_pseudo", "saisie_date", "attente", "jeu", "pause", "collision"
etatJeu = "saisie_pseudo"

# Variables de saisie dans la fenêtre (pseudo et date complète jj/mm/aaaa)
pseudo = ""
age = 0
saisieTexte = ""
messageErreur = ""
validerSaisie = False
lancerPartie = False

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

# Paramètres du fond (scrolling parallax : 2 couches)
backgroundLoinY = 0.0
backgroundProcheY = 0.0

# Paramètres des obstacles (4 paires en vis-à-vis)
obstacleNombre = 4
obstacleWidth = 65
obstacleHeight = 65
obstacleSpace = (hauteur + obstacleHeight) // obstacleNombre
margeBord = 70             # Passage garanti à gauche et à droite pour le vaisseau
ouvertureInitiale = 170    # Ouverture initiale entre les deux obstacles d'une paire
ouvertureActuelle = ouvertureInitiale
ouvertureMinAbsolue = 95   # Ouverture minimale pour que le jeu reste jouable

# Paramètres des items à récolter (activés dès la 3e paire passée)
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

# Compteurs et statistiques de session
countGame = 0
countScore = 0
highScore = 0
countItems = 0
countDetruits = 0
historiqueScores = []

# Variables d'animation (vaisseau et collision)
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

#--- Chargement du Best Score Ever depuis le fichier externe ---#
bestPseudoEver = "Aucun"
bestScoreEver = 0
if os.path.exists(fichierRecord):
    fichier = open(fichierRecord, "r", encoding="utf-8")
    lignesRecord = fichier.readlines()
    fichier.close()
    if len(lignesRecord) >= 2:
        pseudoLu = lignesRecord[0]
        if (len(pseudoLu) > 0) and (pseudoLu[-1] == "\n"):
            pseudoLu = pseudoLu[0:len(pseudoLu) - 1]
        try:
            scoreLu = int(lignesRecord[1])
            bestPseudoEver = pseudoLu
            bestScoreEver = scoreLu
        except ValueError:
            bestPseudoEver = "Aucun"
            bestScoreEver = 0

#--- Paramètres de texte ---#
affichageFont = 'comicsans'
titreTextStyle = pygame.font.SysFont(affichageFont, 34)
ScoreTextStyle = pygame.font.SysFont(affichageFont, 22)
SpeedTextStyle = pygame.font.SysFont(affichageFont, 20)
infoTextStyle = pygame.font.SysFont(affichageFont, 18)
petitTextStyle = pygame.font.SysFont(affichageFont, 15)
boutonTextStyle = pygame.font.SysFont(affichageFont, 22)

#--- Boutons (écrans de saisie, d'attente et de relance) ---#
btnValiderRect = pygame.Rect(140, 535, 145, 50)
btnQuitterSaisieRect = pygame.Rect(315, 535, 145, 50)
btnJouerRect = pygame.Rect(115, 555, 170, 55)
btnQuitterRect = pygame.Rect(315, 555, 170, 55)

#--------------------------------------------------#
#           Création de la fenêtre de jeu          #
#--------------------------------------------------#
fenetre = pygame.display.set_mode((largeur, hauteur))
pygame.display.set_caption("Mon Space Invader")

#--------------------------------------------------#
#               Paramètres des images              #
#--------------------------------------------------#
#--- Arrière-plan Parallax (2 images) ---#
bgLoinImage = pygame.image.load(os.path.join(FileImages, 'background_loin.png'))
backgroundLoin = pygame.transform.scale(bgLoinImage, (largeur, hauteur))

bgProcheImage = pygame.image.load(os.path.join(FileImages, 'background_proche.png'))
backgroundProche = pygame.transform.scale(bgProcheImage, (largeur, hauteur))

#--- Sprites animés du vaisseau (3 images) + versions pivotées gauche/droite ---#
nomsSpritesVaisseau = ['vaisseau_1.png', 'vaisseau_2.png', 'vaisseau_3.png']
vaisseauCentreSprites = []
vaisseauGaucheSprites = []
vaisseauDroiteSprites = []

for nomImg in nomsSpritesVaisseau:
    imgChargee = pygame.image.load(os.path.join(FileImages, nomImg))
    imgRedim = pygame.transform.scale(imgChargee, (vaisseauWidth, vaisseauHeight))
    vaisseauCentreSprites.append(imgRedim)
    vaisseauGaucheSprites.append(pygame.transform.rotate(imgRedim, 15))
    vaisseauDroiteSprites.append(pygame.transform.rotate(imgRedim, -15))

vaisseauRect = pygame.Rect(vaisseauRefX, vaisseauRefY, vaisseauWidth, vaisseauHeight)

#--- Sprites d'animation de collision (3 images) ---#
nomsSpritesExplosion = ['explosion_1.png', 'explosion_2.png', 'explosion_3.png']
explosionSprites = []
for nomImg in nomsSpritesExplosion:
    imgChargee = pygame.image.load(os.path.join(FileImages, nomImg))
    imgRedim = pygame.transform.scale(imgChargee, (explosionSize, explosionSize))
    explosionSprites.append(imgRedim)

#--- Sprites des obstacles (variété aléatoire avec random.choice) ---#
nomsSpritesObstacles = ['obstacle_1.png', 'obstacle_2.png', 'obstacle_3.png']
obstacleSprites = []
for nomImg in nomsSpritesObstacles:
    imgChargee = pygame.image.load(os.path.join(FileImages, nomImg))
    imgRedim = pygame.transform.scale(imgChargee, (obstacleWidth, obstacleHeight))
    obstacleSprites.append(imgRedim)

#--- Image de l'item à récolter ---#
itemImage = pygame.image.load(os.path.join(FileImages, 'item.png'))
itemSprite = pygame.transform.scale(itemImage, (itemWidth, itemHeight))

#--- Listes pour gérer les 4 paires d'obstacles ---#
obstaclesGaucheRect = []
obstaclesDroiteRect = []
obstaclesY = []
obstaclesGaucheActif = []
obstaclesDroiteActif = []
obstaclesGaucheImg = []
obstaclesDroiteImg = []
pairePassee = []

for i in range(obstacleNombre):
    xGauche = random.randint(margeBord, largeur - margeBord - obstacleWidth * 2 - ouvertureActuelle)
    xDroite = xGauche + obstacleWidth + ouvertureActuelle
    yDepart = -obstacleHeight - obstacleSpace * i

    obstaclesGaucheRect.append(pygame.Rect(xGauche, yDepart, obstacleWidth, obstacleHeight))
    obstaclesDroiteRect.append(pygame.Rect(xDroite, yDepart, obstacleWidth, obstacleHeight))
    obstaclesY.append(float(yDepart))
    obstaclesGaucheActif.append(True)
    obstaclesDroiteActif.append(True)
    obstaclesGaucheImg.append(random.choice(obstacleSprites))
    obstaclesDroiteImg.append(random.choice(obstacleSprites))
    pairePassee.append(False)

#--------------------------------------------------#
#                Paramètres des sons               #
#--------------------------------------------------#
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

#--------------------------------------------------#
#                Boucle principale                 #
#--------------------------------------------------#
running = True

while running:

    #--- Gestion des événements ---#
    for event in pygame.event.get():
        # Fermeture par la croix de la fenêtre
        if event.type == pygame.QUIT:
            running = False

        # Événements sur les écrans de saisie (pseudo puis date)
        if (etatJeu == "saisie_pseudo") or (etatJeu == "saisie_date"):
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
        elif etatJeu == "attente":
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
        elif etatJeu == "jeu":
            if event.type == pygame.KEYDOWN:
                # Pause (Bonus 2)
                if event.key == pygame.K_p:
                    etatJeu = "pause"
                    if musiqueChargee:
                        pygame.mixer.music.pause()

                # Tir laser (Shoot'em up)
                if ((event.key == pygame.K_SPACE) or (event.key == pygame.K_UP)) and (tirCooldown == 0):
                    nouveauTir = pygame.Rect(vaisseauRect.x + vaisseauWidth // 2 - tirWidth // 2, vaisseauRect.top - tirHeight, tirWidth, tirHeight)
                    tirsRect.append(nouveauTir)
                    tirCooldown = 12
                    if sonTirCharge:
                        sonTir.play()

        # Événements pendant la pause
        elif etatJeu == "pause":
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_p:
                    etatJeu = "jeu"
                    if musiqueChargee:
                        pygame.mixer.music.unpause()
                if event.key == pygame.K_ESCAPE:
                    running = False

    #--------------------------------------------------#
    #      Validation indépendante pseudo / date       #
    #--------------------------------------------------#
    if validerSaisie:
        validerSaisie = False

        # 1) Validation du pseudo
        if etatJeu == "saisie_pseudo":
            if len(saisieTexte) < 3:
                messageErreur = "Votre pseudo doit contenir au moins 3 caractères."
            elif not(saisieTexte[0].isalpha()):
                messageErreur = "Votre pseudo doit commencer par une lettre."
            else:
                pseudo = saisieTexte
                saisieTexte = ""
                messageErreur = ""
                etatJeu = "saisie_date"

        # 2) Validation de la date complète jj/mm/aaaa (pseudo déjà validé)
        elif etatJeu == "saisie_date":
            if (len(saisieTexte) != 10) or (saisieTexte[2] != "/") or (saisieTexte[5] != "/"):
                messageErreur = "Format attendu : jj/mm/aaaa (exemple : 15/06/2005)."
            else:
                try:
                    jourNaissance = int(saisieTexte[0:2])
                    moisNaissance = int(saisieTexte[3:5])
                    anneeNaissance = int(saisieTexte[6:10])

                    # Vérification du nombre de jours dans le mois (gestion année bissextile)
                    joursParMois = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
                    if ((anneeNaissance % 4 == 0) and (anneeNaissance % 100 != 0)) or (anneeNaissance % 400 == 0):
                        joursParMois[1] = 29

                    if (moisNaissance < 1) or (moisNaissance > 12):
                        messageErreur = "Le mois doit être compris entre 01 et 12."
                    elif (jourNaissance < 1) or (jourNaissance > joursParMois[moisNaissance - 1]):
                        messageErreur = "Ce jour n'existe pas pour le mois indiqué."
                    else:
                        # Calcul précis de l'âge à partir de la date complète
                        maintenant = datetime.now()
                        age = maintenant.year - anneeNaissance
                        if (maintenant.month < moisNaissance) or ((maintenant.month == moisNaissance) and (maintenant.day < jourNaissance)):
                            age -= 1

                        if (age >= 5) and (age <= 120):
                            # Réglage de la vitesse initiale en fonction de l'âge
                            if age <= 6:
                                initialSpeed = 1
                            elif age <= 8:
                                initialSpeed = 2
                            elif age <= 10:
                                initialSpeed = 3
                            elif age < 12:
                                initialSpeed = 4
                            else:
                                initialSpeed = 5

                            obstacleSpeed = initialSpeed
                            saisieTexte = ""
                            messageErreur = ""
                            etatJeu = "attente"
                        else:
                            messageErreur = "Vous devez avoir entre 5 et 120 ans (inclus) pour jouer."
                except ValueError:
                    messageErreur = "La date doit contenir uniquement des chiffres (jj/mm/aaaa)."

    #--------------------------------------------------#
    #         Réinitialisation d'une nouvelle manche   #
    #--------------------------------------------------#
    if lancerPartie:
        lancerPartie = False
        etatJeu = "jeu"

        # Réinitialisation de tous les paramètres de manche
        obstacleSpeed = initialSpeed
        ouvertureActuelle = ouvertureInitiale
        countScore = 0
        countItems = 0
        countDetruits = 0
        tirsRect = []
        tirCooldown = 0
        explosionsObsX = []
        explosionsObsY = []
        explosionsObsIndex = []
        explosionsObsCompteur = []
        sonVolCooldown = 0
        itemActif = False

        # Repositionnement du vaisseau au centre en bas
        vaisseauRect.x = vaisseauRefX
        vaisseauRect.y = vaisseauRefY

        # Repositionnement aléatoire des 4 paires d'obstacles hors écran
        for i in range(obstacleNombre):
            xGauche = random.randint(margeBord, largeur - margeBord - obstacleWidth * 2 - ouvertureActuelle)
            xDroite = xGauche + obstacleWidth + ouvertureActuelle
            yDepart = -obstacleHeight - obstacleSpace * i

            obstaclesGaucheRect[i].x = xGauche
            obstaclesGaucheRect[i].y = yDepart
            obstaclesDroiteRect[i].x = xDroite
            obstaclesDroiteRect[i].y = yDepart
            obstaclesY[i] = float(yDepart)
            obstaclesGaucheActif[i] = True
            obstaclesDroiteActif[i] = True
            obstaclesGaucheImg[i] = random.choice(obstacleSprites)
            obstaclesDroiteImg[i] = random.choice(obstacleSprites)
            pairePassee[i] = False

        # Lancement de la musique de fond en boucle
        if musiqueChargee:
            pygame.mixer.music.play(-1)

    #--------------------------------------------------#
    #       Gestion du fond (Scrolling Parallax)       #
    #--------------------------------------------------#
    fenetre.fill(noir)

    if etatJeu == "jeu":
        vitesseFond = obstacleSpeed
    elif (etatJeu == "pause") or (etatJeu == "collision"):
        vitesseFond = 0
    else:
        vitesseFond = initialSpeed

    # Couche lointaine (plus lente) et couche proche (même vitesse que les obstacles)
    backgroundLoinY += vitesseFond * 0.4
    if backgroundLoinY >= hauteur:
        backgroundLoinY -= hauteur

    backgroundProcheY += vitesseFond
    if backgroundProcheY >= hauteur:
        backgroundProcheY -= hauteur

    fenetre.blit(backgroundLoin, (0, int(backgroundLoinY)))
    fenetre.blit(backgroundLoin, (0, int(backgroundLoinY) - hauteur))
    fenetre.blit(backgroundProche, (0, int(backgroundProcheY)))
    fenetre.blit(backgroundProche, (0, int(backgroundProcheY) - hauteur))

    #--------------------------------------------------#
    #      Écrans de saisie (pseudo / date complète)   #
    #--------------------------------------------------#
    if (etatJeu == "saisie_pseudo") or (etatJeu == "saisie_date"):
        pygame.draw.rect(fenetre, blanc, (40, 220, largeur - 80, 420))
        pygame.draw.rect(fenetre, bleu, (40, 220, largeur - 80, 420), 4)

        titreSurface = titreTextStyle.render("Mon Space Invader", 1, bleu)
        fenetre.blit(titreSurface, (largeur // 2 - titreSurface.get_width() // 2, 245))

        if etatJeu == "saisie_pseudo":
            promptTexte = "Entrez votre pseudo (min. 3 car., commence par une lettre) :"
        else:
            promptTexte = f"Bonjour {pseudo} ! Date de naissance (jj/mm/aaaa) :"

        promptSurface = petitTextStyle.render(promptTexte, 1, noir)
        fenetre.blit(promptSurface, (largeur // 2 - promptSurface.get_width() // 2, 320))

        # Zone de saisie
        pygame.draw.rect(fenetre, gris, (100, 365, 400, 50))
        pygame.draw.rect(fenetre, noir, (100, 365, 400, 50), 2)
        texteTapeSurface = ScoreTextStyle.render(saisieTexte, 1, noir)
        fenetre.blit(texteTapeSurface, (115, 375))

        # Message d'erreur bienveillant
        if messageErreur != "":
            erreurSurface = petitTextStyle.render(messageErreur, 1, rouge)
            fenetre.blit(erreurSurface, (largeur // 2 - erreurSurface.get_width() // 2, 435))

        aideSurface = petitTextStyle.render("Appuyez sur Entrée ou cliquez sur Valider", 1, noir)
        fenetre.blit(aideSurface, (largeur // 2 - aideSurface.get_width() // 2, 480))

        # Boutons Valider et Quitter
        pygame.draw.rect(fenetre, vert, btnValiderRect)
        pygame.draw.rect(fenetre, rouge, btnQuitterSaisieRect)
        txtValider = boutonTextStyle.render("Valider", 1, blanc)
        txtQuitter = boutonTextStyle.render("Quitter", 1, blanc)
        fenetre.blit(txtValider, (btnValiderRect.x + (btnValiderRect.width - txtValider.get_width()) // 2, btnValiderRect.y + 10))
        fenetre.blit(txtQuitter, (btnQuitterSaisieRect.x + (btnQuitterSaisieRect.width - txtQuitter.get_width()) // 2, btnQuitterSaisieRect.y + 10))

        pygame.display.update()
        pygame.time.Clock().tick(60)
        continue

    #--------------------------------------------------#
    #          Écran d'attente et de relance           #
    #--------------------------------------------------#
    if etatJeu == "attente":
        pygame.draw.rect(fenetre, blanc, (35, 110, largeur - 70, 740))
        pygame.draw.rect(fenetre, bleu, (35, 110, largeur - 70, 740), 4)

        if countGame == 0:
            # Écran d'accueil initial (sans obstacles)
            titreSurface = titreTextStyle.render("Mon Space Invader", 1, bleu)
            fenetre.blit(titreSurface, (largeur // 2 - titreSurface.get_width() // 2, 145))

            msgAge = ScoreTextStyle.render(f"Bienvenue {pseudo} ({age} ans) !", 1, noir)
            msgVitesse = infoTextStyle.render(f"Vitesse initiale réglée selon votre âge : {initialSpeed}", 1, bleu)
            msgRecord = infoTextStyle.render(f"Best Score Ever : {bestScoreEver} ({bestPseudoEver})", 1, vert)

            fenetre.blit(msgAge, (largeur // 2 - msgAge.get_width() // 2, 235))
            fenetre.blit(msgVitesse, (largeur // 2 - msgVitesse.get_width() // 2, 285))
            fenetre.blit(msgRecord, (largeur // 2 - msgRecord.get_width() // 2, 345))

            texteBoutonJouer = "Démarrer"
        else:
            # Écran de relance après au moins une manche
            titreSurface = titreTextStyle.render("Fin de manche", 1, bleu)
            fenetre.blit(titreSurface, (largeur // 2 - titreSurface.get_width() // 2, 130))

            # Message bienveillant personnalisé selon le pseudo et le score
            if countScore == 0:
                messageScore = f"Courage {pseudo}, la prochaine manche sera la bonne !"
            elif countScore <= 3:
                messageScore = f"Bon début {pseudo}, continue comme ça !"
            elif countScore <= 10:
                messageScore = f"Bien joué {pseudo}, beau parcours !"
            else:
                messageScore = f"Félicitations {pseudo}, quel superbe score !"

            # Calcul des statistiques de la session (Bonus 3 : moyenne + Top 3)
            sommeScores = 0
            for scoreManche in historiqueScores:
                sommeScores += scoreManche
            moyenneScores = round(sommeScores / len(historiqueScores), 1)

            scoresTries = sorted(historiqueScores, reverse=True)
            texteTop3 = ""
            nbTop = len(scoresTries)
            if nbTop > 3:
                nbTop = 3
            for k in range(nbTop):
                if k > 0:
                    texteTop3 += "  |  "
                texteTop3 += f"#{k + 1} : {scoresTries[k]}"

            surfMsg = petitTextStyle.render(messageScore, 1, bleu)
            surfScore = ScoreTextStyle.render(f"Score final : {countScore}", 1, noir)
            surfHigh = infoTextStyle.render(f"High Score (session) : {highScore}", 1, noir)
            surfBest = infoTextStyle.render(f"Best Score Ever : {bestScoreEver} ({bestPseudoEver})", 1, vert)
            surfBonus = petitTextStyle.render(f"Items récoltés : {countItems}   |   Obstacles détruits : {countDetruits}", 1, noir)
            surfMoyenne = petitTextStyle.render(f"Manches jouées : {countGame}   |   Moyenne : {moyenneScores}", 1, noir)
            surfTop3 = petitTextStyle.render(f"Top 3 session : {texteTop3}", 1, noir)

            fenetre.blit(surfMsg, (largeur // 2 - surfMsg.get_width() // 2, 190))
            fenetre.blit(surfScore, (largeur // 2 - surfScore.get_width() // 2, 235))
            fenetre.blit(surfHigh, (largeur // 2 - surfHigh.get_width() // 2, 275))
            fenetre.blit(surfBest, (largeur // 2 - surfBest.get_width() // 2, 315))
            fenetre.blit(surfBonus, (largeur // 2 - surfBonus.get_width() // 2, 360))
            fenetre.blit(surfMoyenne, (largeur // 2 - surfMoyenne.get_width() // 2, 400))
            fenetre.blit(surfTop3, (largeur // 2 - surfTop3.get_width() // 2, 435))

            texteBoutonJouer = "Rejouer"

        # Signal de démarrage et boutons cliquables
        gamePlay = infoTextStyle.render("Appuyez sur espace pour démarrer le jeu", 1, noir)
        fenetre.blit(gamePlay, (largeur // 2 - gamePlay.get_width() // 2, 500))

        pygame.draw.rect(fenetre, vert, btnJouerRect)
        pygame.draw.rect(fenetre, rouge, btnQuitterRect)
        txtJouer = boutonTextStyle.render(texteBoutonJouer, 1, blanc)
        txtQuitter = boutonTextStyle.render("Quitter", 1, blanc)
        fenetre.blit(txtJouer, (btnJouerRect.x + (btnJouerRect.width - txtJouer.get_width()) // 2, btnJouerRect.y + 12))
        fenetre.blit(txtQuitter, (btnQuitterRect.x + (btnQuitterRect.width - txtQuitter.get_width()) // 2, btnQuitterRect.y + 12))

        # Rappel des commandes
        cmd1 = petitTextStyle.render("Déplacement : Flèche gauche / Flèche droite", 1, noir)
        cmd2 = petitTextStyle.render("Tirer : Barre d'espace ou Flèche haut", 1, noir)
        cmd3 = petitTextStyle.render("Mettre en pause : P   |   Quitter : Escape", 1, noir)
        fenetre.blit(cmd1, (largeur // 2 - cmd1.get_width() // 2, 665))
        fenetre.blit(cmd2, (largeur // 2 - cmd2.get_width() // 2, 700))
        fenetre.blit(cmd3, (largeur // 2 - cmd3.get_width() // 2, 735))

        pygame.display.update()
        pygame.time.Clock().tick(60)
        continue

    #--------------------------------------------------#
    #             Écran de pause (Bonus 2)             #
    #--------------------------------------------------#
    if etatJeu == "pause":
        # On redessine la scène figée derrière le panneau de pause
        for i in range(obstacleNombre):
            if obstaclesGaucheActif[i]:
                fenetre.blit(obstaclesGaucheImg[i], (obstaclesGaucheRect[i].x, obstaclesGaucheRect[i].y))
            if obstaclesDroiteActif[i]:
                fenetre.blit(obstaclesDroiteImg[i], (obstaclesDroiteRect[i].x, obstaclesDroiteRect[i].y))
        for k in range(len(explosionsObsIndex)):
            fenetre.blit(explosionSprites[explosionsObsIndex[k]], (explosionsObsX[k], explosionsObsY[k]))
        if itemActif:
            fenetre.blit(itemSprite, (itemRect.x, itemRect.y))
        fenetre.blit(vaisseauCentreSprites[animVaisseauIndex], (vaisseauRect.x, vaisseauRect.y))

        pygame.draw.rect(fenetre, blanc, (110, 380, largeur - 220, 170))
        pygame.draw.rect(fenetre, bleu, (110, 380, largeur - 220, 170), 4)
        txtPause = titreTextStyle.render("PAUSE", 1, bleu)
        txtReprendre = infoTextStyle.render("Appuyez sur P pour reprendre", 1, noir)
        fenetre.blit(txtPause, (largeur // 2 - txtPause.get_width() // 2, 410))
        fenetre.blit(txtReprendre, (largeur // 2 - txtReprendre.get_width() // 2, 475))

        pygame.display.update()
        pygame.time.Clock().tick(60)
        continue

    #--------------------------------------------------#
    #       Animation de collision avant relance       #
    #--------------------------------------------------#
    if etatJeu == "collision":
        # Affichage des obstacles figés
        for i in range(obstacleNombre):
            if obstaclesGaucheActif[i]:
                fenetre.blit(obstaclesGaucheImg[i], (obstaclesGaucheRect[i].x, obstaclesGaucheRect[i].y))
            if obstaclesDroiteActif[i]:
                fenetre.blit(obstaclesDroiteImg[i], (obstaclesDroiteRect[i].x, obstaclesDroiteRect[i].y))

        for k in range(len(explosionsObsIndex)):
            fenetre.blit(explosionSprites[explosionsObsIndex[k]], (explosionsObsX[k], explosionsObsY[k]))

        # Animation d'explosion centrée sur le vaisseau
        spriteExp = explosionSprites[explosionIndex]
        expX = vaisseauRect.x + (vaisseauWidth - explosionSize) // 2
        expY = vaisseauRect.y + (vaisseauHeight - explosionSize) // 2
        fenetre.blit(spriteExp, (expX, expY))

        explosionCompteur += 1
        if explosionCompteur >= 8:
            explosionCompteur = 0
            explosionIndex += 1

        # Fin de l'animation de collision -> sauvegarde et passage à l'écran de relance
        if explosionIndex >= len(explosionSprites):
            countGame += 1
            historiqueScores.append(countScore)

            if countScore > highScore:
                highScore = countScore

            # Mise à jour du Best Score Ever dans le fichier externe
            if countScore > bestScoreEver:
                bestScoreEver = countScore
                bestPseudoEver = pseudo
                fichier = open(fichierRecord, "w", encoding="utf-8")
                fichier.write(f"{bestPseudoEver}\n{bestScoreEver}")
                fichier.close()

            etatJeu = "attente"

        pygame.display.flip()
        pygame.time.Clock().tick(60)
        continue

    #--------------------------------------------------#
    #                LOGIQUE DE JEU                    #
    #--------------------------------------------------#
    if tirCooldown > 0:
        tirCooldown -= 1
    if sonVolCooldown > 0:
        sonVolCooldown -= 1

    #--- Gestion des obstacles ---#
    for i in range(obstacleNombre):
        obstaclesY[i] += obstacleSpeed
        obstaclesGaucheRect[i].y = int(obstaclesY[i])
        obstaclesDroiteRect[i].y = int(obstaclesY[i])

        # Repositionnement en haut avec nouvelle position horizontale aléatoire
        if obstaclesGaucheRect[i].top > hauteur:
            xGauche = random.randint(margeBord, largeur - margeBord - obstacleWidth * 2 - ouvertureActuelle)
            xDroite = xGauche + obstacleWidth + ouvertureActuelle

            obstaclesY[i] = float(-obstacleHeight)
            obstaclesGaucheRect[i].x = xGauche
            obstaclesGaucheRect[i].y = -obstacleHeight
            obstaclesDroiteRect[i].x = xDroite
            obstaclesDroiteRect[i].y = -obstacleHeight
            obstaclesGaucheActif[i] = True
            obstaclesDroiteActif[i] = True
            obstaclesGaucheImg[i] = random.choice(obstacleSprites)
            obstaclesDroiteImg[i] = random.choice(obstacleSprites)
            pairePassee[i] = False

        # Affichage des obstacles encore actifs
        if obstaclesGaucheActif[i]:
            fenetre.blit(obstaclesGaucheImg[i], (obstaclesGaucheRect[i].x, obstaclesGaucheRect[i].y))
        if obstaclesDroiteActif[i]:
            fenetre.blit(obstaclesDroiteImg[i], (obstaclesDroiteRect[i].x, obstaclesDroiteRect[i].y))

    #--- Gestion des items à récolter ---#
    if countScore >= 3:
        if not(itemActif):
            itemRect.x = random.randint(margeBord, largeur - margeBord - itemWidth)
            itemY = float(-itemHeight - 50)
            itemRect.y = int(itemY)
            itemActif = True
        else:
            itemY += obstacleSpeed
            itemRect.y = int(itemY)
            fenetre.blit(itemSprite, (itemRect.x, itemRect.y))

            if vaisseauRect.colliderect(itemRect):
                countItems += 1
                itemActif = False
                if sonItemCharge:
                    sonItem.play()
            elif itemRect.top > hauteur:
                itemActif = False

    #--- Gestion des tirs laser ---#
    for j in range(len(tirsRect) - 1, -1, -1):
        tirsRect[j].y -= tirSpeed
        pygame.draw.rect(fenetre, cyan, tirsRect[j])

        tirSupprime = False
        if tirsRect[j].bottom < 0:
            del tirsRect[j]
            tirSupprime = True

        if not(tirSupprime):
            for i in range(obstacleNombre):
                if obstaclesGaucheActif[i] and tirsRect[j].colliderect(obstaclesGaucheRect[i]):
                    obstaclesGaucheActif[i] = False
                    countDetruits += 1
                    explosionsObsX.append(obstaclesGaucheRect[i].x + (obstacleWidth - explosionSize) // 2)
                    explosionsObsY.append(obstaclesGaucheRect[i].y + (obstacleHeight - explosionSize) // 2)
                    explosionsObsIndex.append(0)
                    explosionsObsCompteur.append(0)
                    if sonCollisionCharge:
                        sonCollision.play()
                    del tirsRect[j]
                    break
                if obstaclesDroiteActif[i] and tirsRect[j].colliderect(obstaclesDroiteRect[i]):
                    obstaclesDroiteActif[i] = False
                    countDetruits += 1
                    explosionsObsX.append(obstaclesDroiteRect[i].x + (obstacleWidth - explosionSize) // 2)
                    explosionsObsY.append(obstaclesDroiteRect[i].y + (obstacleHeight - explosionSize) // 2)
                    explosionsObsIndex.append(0)
                    explosionsObsCompteur.append(0)
                    if sonCollisionCharge:
                        sonCollision.play()
                    del tirsRect[j]
                    break

    #--- Gestion des explosions d'obstacles détruits ---#
    for k in range(len(explosionsObsIndex) - 1, -1, -1):
        fenetre.blit(explosionSprites[explosionsObsIndex[k]], (explosionsObsX[k], explosionsObsY[k]))
        explosionsObsCompteur[k] += 1
        if explosionsObsCompteur[k] >= 6:
            explosionsObsCompteur[k] = 0
            explosionsObsIndex[k] += 1
            if explosionsObsIndex[k] >= len(explosionSprites):
                del explosionsObsX[k]
                del explosionsObsY[k]
                del explosionsObsIndex[k]
                del explosionsObsCompteur[k]

    #--- Gestion du vaisseau ---#
    animVaisseauCompteur += 1
    if animVaisseauCompteur >= 6:
        animVaisseauCompteur = 0
        animVaisseauIndex += 1
        if animVaisseauIndex >= len(vaisseauCentreSprites):
            animVaisseauIndex = 0

    keys_pressed = pygame.key.get_pressed()
    vaisseauAffiche = vaisseauCentreSprites[animVaisseauIndex]
    vaisseauBouge = False

    if keys_pressed[pygame.K_LEFT] and not(keys_pressed[pygame.K_RIGHT]):
        vaisseauRect.x -= vaisseauSpeed
        vaisseauAffiche = vaisseauGaucheSprites[animVaisseauIndex]
        vaisseauBouge = True
    elif keys_pressed[pygame.K_RIGHT] and not(keys_pressed[pygame.K_LEFT]):
        vaisseauRect.x += vaisseauSpeed
        vaisseauAffiche = vaisseauDroiteSprites[animVaisseauIndex]
        vaisseauBouge = True

    if vaisseauBouge and sonVolCharge and (sonVolCooldown == 0):
        sonVol.play()
        sonVolCooldown = 15

    # Blocage aux bords gauche et droit de la fenêtre
    if vaisseauRect.x < 0:
        vaisseauRect.x = 0
    if vaisseauRect.right > largeur:
        vaisseauRect.right = largeur

    decalageX = (vaisseauAffiche.get_width() - vaisseauWidth) // 2
    fenetre.blit(vaisseauAffiche, (vaisseauRect.x - decalageX, vaisseauRect.y))

    #--- Collisions vaisseau-obstacles et gestion du score + difficulté ---#
    for i in range(obstacleNombre):
        toucheGauche = obstaclesGaucheActif[i] and vaisseauRect.colliderect(obstaclesGaucheRect[i])
        toucheDroite = obstaclesDroiteActif[i] and vaisseauRect.colliderect(obstaclesDroiteRect[i])

        if toucheGauche or toucheDroite:
            if musiqueChargee:
                pygame.mixer.music.stop()
            if sonCollisionCharge:
                sonCollision.play()
            explosionIndex = 0
            explosionCompteur = 0
            etatJeu = "collision"
            break

        # Incrémentation du score au passage d'une paire (1 seule fois grâce au flag)
        if (not(pairePassee[i])) and (obstaclesGaucheRect[i].top > vaisseauRect.bottom):
            countScore += 1
            pairePassee[i] = True

            # Évolution progressive activée dès la 3e paire d'obstacles passée
            if countScore >= 3:
                if obstacleSpeed < initialSpeed + 6:
                    obstacleSpeed = round(obstacleSpeed + 0.5, 1)
                if ouvertureActuelle > ouvertureMinAbsolue:
                    ouvertureActuelle -= 5

    #--------------------------------------------------#
    #            Affichage des paramètres (HUD)        #
    #--------------------------------------------------#
    pygame.draw.rect(fenetre, blanc, (alignLeft - 5, 8, 225, 150))
    pygame.draw.rect(fenetre, bleu, (alignLeft - 5, 8, 225, 150), 2)

    gameScore = ScoreTextStyle.render(f"Score : {countScore}", 1, noir)
    gameHighScore = SpeedTextStyle.render(f"High score : {highScore}", 1, noir)
    gameSpeed = SpeedTextStyle.render(f"Vitesse : {obstacleSpeed}", 1, noir)
    gameItems = SpeedTextStyle.render(f"Items : {countItems}", 1, vert)
    gameDetruits = SpeedTextStyle.render(f"Détruits : {countDetruits}", 1, bleu)

    fenetre.blit(gameScore, (alignLeft, 12))
    fenetre.blit(gameHighScore, (alignLeft, 42))
    fenetre.blit(gameSpeed, (alignLeft, 70))
    fenetre.blit(gameItems, (alignLeft, 98))
    fenetre.blit(gameDetruits, (alignLeft, 126))

    # Indication Pause en haut à droite
    pygame.draw.rect(fenetre, blanc, (largeur - 115, 8, 105, 34))
    pygame.draw.rect(fenetre, bleu, (largeur - 115, 8, 105, 34), 2)
    txtHudPause = petitTextStyle.render("Pause : P", 1, noir)
    fenetre.blit(txtHudPause, (largeur - 102, 14))

    #--------------------------------------------------#
    #          Rafraîchissement de la fenêtre          #
    #--------------------------------------------------#
    pygame.display.flip()
    pygame.time.Clock().tick(60)

# Quitter Pygame proprement
pygame.quit()
