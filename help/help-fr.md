# SmartSandbox
Guide d'utilisation de SmartSandbox · Le contenu suit la langue de l'interface

*[English](help-en-US.md) · [Čeština](help-cs.md) · [Deutsch](help-de.md) · [Español](help-es.md) · [Français](help-fr.md) · [Italiano](help-it.md) · [日本語](help-ja.md) · [한국어](help-ko.md) · [Polski](help-pl.md) · [Português (Brasil)](help-pt-BR.md) · [Русский](help-ru.md) · [Türkçe](help-tr.md) · [简体中文](help-zh-Hans.md) · [繁體中文](help-zh-Hant.md)*


## Démarrage rapide
- Tracer des objets
  - Choisissez une flèche, un itinéraire, une zone, un texte ou un repère, puis cliquez sur la carte comme indiqué.
- Changer de vue
  - « Vue » alterne entre 2D, 3D et mode fractionné. En 3D, vous pouvez ajuster le relief, l'éclairage et la météo.
- Découper le bac à sable
  - Activez le bac à sable physique pour découper la zone affichée en scène 3D locale, puis réglez l'exagération et le style du socle.
- Lancer la lecture
  - Définissez les plages des objets et les images clés de la caméra, puis lancez la lecture par le bouton ou la barre d'espace.

![Vue d'ensemble de l'interface](media/overview.png)


## Vue d'ensemble de l'interface
La fenêtre se divise en cinq zones de haut en bas. Les connaître accélère le dessin et la lecture.
- Barre de titre : icône de l'application, Retour / Accueil / Suivant, paramètres, aide et un bouton Mise à jour qui n'apparaît que si une nouvelle version existe.
- Barre d'outils : fichiers, annuler/rétablir, outils de dessin, chronologie, présentation, localisation, bac à sable et environnement.
- Espace cartographique : carte 2D en haut, scène 3D en bas. « Vue » permet de passer du volet unique au mode fractionné.
- Panneau des propriétés et chronologie à droite : sélectionnez un objet pour le modifier ; la chronologie gère les plages d'affichage et les images clés de la caméra.

## Barre d'outils en bref
L'illustration montre la barre d'outils supérieure. Le tableau présente chaque icône de gauche à droite. Les outils de dessin se commandent par clics sur la carte ; Échap annule et Entrée termine.

![Barre d'outils en bref](media/toolbar.png)

### Fichiers et données
- Fichier
  - Nouveau, ouvert, enregistré, importé et exporté
- Enregistrer / Annuler / Rétablir
  - Enregistrer le bac à sable actuel ; annuler ou rétablir la dernière action (Ctrl+S / Ctrl+Z / Ctrl+Y).

### Outils de dessin
- Sélection
  - Sélectionner et déplacer des objets ; Suppr retire la sélection.
- Flèche
  - Cliquez d'abord sur la queue, puis sur la pointe. Idéal pour une direction unique.
  - Cliquez sur au moins trois points de contrôle pour tracer un itinéraire courbe.
- Queue d'aronde / tenaille
  - Tracez des flèches spéciales avec plusieurs points pour exprimer l'encerclement ou l'attaque en tenaille.
- Itinéraire
  - Cliquez sur plusieurs points pour former une polyligne, utile pour les itinéraires et lignes de ravitaillement.
- Zone
  - Cliquez sur au moins trois sommets pour délimiter une zone : responsabilité, portée ou situation.
- Texte
  - Cliquez pour placer une étiquette ; modifiez son texte et son style dans le panneau de droite.
- Repère
  - Cliquez pour poser un repère ponctuel ; changez son icône depuis la bibliothèque de symboles.
- Trace GPX
  - Importez un fichier GPX pour superposer une trace enregistrée ailleurs.

### Chronologie et lecture
- Chronologie
  - Afficher ou masquer la chronologie de lecture et définir les plages de temps des objets et les images clés de la caméra.
- Présentation
  - Lire la simulation en plein écran, idéal pour les présentations.

### Vues et scènes
- Localisation
  - Le menu de positionnement propose trois méthodes : obtenir l'emplacement de l'appareil, saisir les coordonnées de latitude et de longitude et rechercher par nom de lieu (service gratuit, aucune clé API requise).
- Bac à sable
  - Activez le bac à sable physique pour découper la zone affichée en scène 3D locale, puis réglez l'exagération et le style du socle.
- Environnement
  - Ajuster l'éclairage, les ombres et la météo de la scène 3D.
- Fond de carte
  - Basculer entre terrain, imagerie, rues, fond sombre ou fond personnalisé.
- Mode d'affichage
  - « Vue » alterne entre 2D, 3D et mode fractionné. En 3D, vous pouvez ajuster le relief, l'éclairage et la météo.

![Outils de dessin](media/draw.png)


## Trois façons de se repérer
- Emplacement de l'appareil
  - Obtenez la position actuelle via le service système et rejoignez-la. L'autorisation de localisation est requise au premier usage.
- Coordonner le positionnement
  - Saisissez latitude et longitude pour rejoindre un point, ou passez en mode repère pour en créer un aux coordonnées données.
- Positionnement du nom de lieu
  - Recherchez un lieu et rejoignez-le. La recherche utilise les services ArcGIS et nécessite une connexion réseau.

![Trois façons de se repérer](media/locate.png)


## Vues et scènes
La touche V alterne carte 2D, scène 3D et vue fractionnée. En mode fractionné, les deux caméras restent synchronisées.
- Carte 2D
- Scène 3D
- Vue fractionnée
La scène 3D gère le relief, l'imagerie et les fonds de rues ; l'inclinaison et l'azimut se règlent dans l'affichage de la barre d'outils.

## Table de sable physique
Le bac à sable découpe la zone 2D affichée en une scène 3D locale, pour mieux voir le relief et les relations spatiales des tracés.
- Activation : génère le bac à sable à partir de la zone affichée ; modifier la zone le redécoupe. Exagération du relief : amplifie les différences d'altitude de 1 à 5 fois.
- Base : Les parois latérales peuvent être affichées et la couleur sélectionnée ; la couleur d’arrière-plan est utilisée pour mettre en valeur l’intrigue. Après réglage, la barre d'état affichera l'élévation du centre de la table de sable pour une vérification facile.
- Remarque : basculer le bac à sable reconstruit la scène 3D ; la caméra peut nécessiter un nouveau réglage.

![Table de sable physique](media/table.png)


## Environnement et météo
- Éclairage : la date et l'heure déplacent le soleil. Les ombres et leur intensité sont paramétrables, avec animation de la journée.
- Météo : ensoleillé, nuageux, pluie, neige et brouillard, avec intensité réglable. La scène 3D globale utilise la météo native ; le bac à sable la simule par superposition.
- La météo et la lumière ne changent que l'apparence ; elles ne modifient ni les tracés ni les positions géographiques.

## Chronologie et lecture
- Plage d'un objet : sélectionnez-le et définissez début et fin ; pendant la lecture, il apparaît ou se cache selon cette plage.
- Images clés de la caméra : enregistrez position, inclinaison et azimut à un instant ; la lecture interpole doucement entre elles.
- La barre d'espace lance ou pause ; Arrêt revient au début ; « Présentation » lit en plein écran, idéal pour un exposé.

![Chronologie et lecture](media/timeline.png)


## Fichiers et données
- Nouveau vide le bac à sable ; Ouvrir charge un projet enregistré ; Enregistrer (Ctrl+S) écrit objets, bac à sable et environnement dans un fichier local.
- Les traces GPX peuvent être importées. Toutes les données restent sur cet appareil et ne sont jamais téléversées automatiquement.

## Abonnement requis
L'abonnement mensuel SmartSandbox comprend : l'enregistrement et l'ouverture de sandbox, la mise en page d'impression et l'enregistrement vidéo. Abonnez-vous pour continuer à utiliser cette fonction.
- Sans abonnement, le filigrane ne peut pas être désactivé et reste à pleine intensité. Abonnez-vous pour le désactiver ou l'atténuer.
- Microsoft Store est indisponible pour le moment (version de développement ou pas encore publiée). Installez la version du Store et réessayez.
- Abonnement activé
- L'abonnement n'a pas abouti. Réessayez plus tard.

## Paramètres et personnalisation
Cliquez sur le engrenage de la barre de titre : vous pouvez changer langue et thème, configurer le filigrane, le démarrage automatique et l'icône de la barre des tâches, et consulter les diagnostics.
Les changements de langue et de thème sont immédiats ; tous les textes, y compris cette page, suivent la langue choisie.

![Paramètres et personnalisation](media/settings.png)


## Raccourcis clavier
- Ctrl + Z
  - Annuler la dernière action
- Ctrl + Y
  - Rétablir l'action annulée
- Ctrl + S
  - Enregistrer le projet actuel
- Delete
  - Supprimer l'objet sélectionné
- R
  - Inverser le sens de la flèche
- Enter
  - Terminer le dessin en cours
- Esc
  - Annuler le dessin ou la sélection
- Space
  - Lire / mettre en pause
- V
  - Parcourir les vues

## Questions fréquentes

### Pourquoi le premier chargement est-il lent ?
Au premier lancement, les fonds et données de relief sont téléchargés : c'est normal. Ensuite, tout est beaucoup plus rapide.

### Recherche de lieux ou fond de carte absent ?
Vérifiez la connexion réseau. Les fonds de carte et la recherche de lieux utilisent des services publics gratuits ; aucune clé API n'est nécessaire.

### Aucun changement après l'exagération du relief ?
Vérifiez que le bac à sable est actif. L'exagération agit sur les tuiles d'altitude ; en terrain plat l'effet est faible. La barre d'état affiche l'altitude.

### Météo peu visible dans le bac à sable ?
Le bac à sable est une scène locale sans météo native ; elle est simulée par superposition. Augmentez l'intensité.

### Pourquoi n'y a-t-il pas de bouton Mise à jour ?
Il n'apparaît que lorsque le Store détecte une version plus récente. Si vous êtes à jour, il reste masqué.

![Aide](media/help.png)


---
[Support home](../index.md) · [隐私政策](../privacy.md)
