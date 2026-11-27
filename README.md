# 🚆 Trafico

Projet Python permettant de récupérer les prochains départs de trains sur certains trajets, à partir des données d’Île-de-France Mobilités.

## Structure du projet

```text
trafico-idfm/
├── README.md                  # Présentation, données utilisées et installation
├── pyproject.toml             # Métadonnées du projet et dépendances Python
├── src/
│   ├── config.py              # Chargement des variables d'environnement
│   ├── api/
│   │   ├── main.py            # Application FastAPI
│   │   ├── models.py          # Modèles de données
│   │   ├── domain/
│   │   │   ├── core.py        # Logique métier commune
│   │   │   ├── metro.py       # Gestion des données métro
│   │   │   ├── rer.py         # Gestion des données RER
│   │   │   └── trafic_message.py # Gestion des messages d'information trafic
│   │   └── routers/
│   │       └── trajets.py     # Routes HTTP liées aux trajets
│   ├── conf/
│   │   └── ref.json           # Référentiel des lignes, gares et trajets
│   ├── dashboard/
│   │   ├── dashboard.html     # Modèle HTML de l'affichage
│   │   ├── pygame_dashboard.py # Rendu du tableau des départs en Pygame
│   │   └── screen_display_process.py # Génération et affichage sur l'écran Waveshare
│   ├── data/
│   │   └── output_payload.json # Exemple de données générées
│   ├── services/
│   │   ├── idfm_api.py        # Accès aux API Île-de-France Mobilités
│   │   └── telegram_api.py    # Envoi de messages via Telegram
│   ├── telegram/
│   │   ├── main.py            # Point d'entrée du bot Telegram
│   │   ├── dispatcher.py      # Configuration du dispatcher aiogram
│   │   ├── filter.py          # Filtres des mises à jour Telegram
│   │   ├── handlers.py        # Gestionnaires des commandes
│   │   └── schedule.py        # Planification des notifications
│   └── tools/
│       └── helpers.py         # Fonctions utilitaires
├── deployment/
│   ├── DEPLOY.md              # Procédure de déploiement sur Raspberry Pi
│   ├── raspberrypi/
│   │   ├── api.service        # Service systemd de l'API
│   │   ├── telegram.service   # Service systemd du bot Telegram
│   │   ├── infos_raspberrypi.png
│   │   └── ...                # Ressources associées au Raspberry Pi
│   └── waveshare_screen/
│       ├── activate-lcd.service # Activation de l'écran LCD
│       ├── screen.service      # Service systemd de l'affichage
│       ├── boot_firmware_*.txt # Configuration du firmware Raspberry Pi
│       ├── screen_config.txt   # Configuration de l'écran
│       ├── packages-manual.txt # Dépendances système documentées
│       └── test_touchscreen.py # Test de l'écran tactile
└── tests/
    └── script.py              # Script de tests ou d'expérimentation
```

## Sources de données
- **Requête unitaire** (Prochains passages - requête unitaire): [API PRIM IDFM — Requête unitaire](https://prim.iledefrance-mobilites.fr/fr/apis/idfm-ivtr-requete_unitaire)
- **Info Trafic** (Messages affichés sur les écrans): [API PRIM IDFM — General message](https://prim.iledefrance-mobilites.fr/fr/apis/idfm-ivtr-info_trafic) 
- **Référentiels Lignes et Arrêts** : [Île-de-France Mobilités — Arrêts et lignes](https://data.iledefrance-mobilites.fr/explore/dataset/arrets-lignes/information/?disjunctive.route_long_name&disjunctive.id)


## Données utilisées

| Champ | Description |
|---|---|
| `MonitoringRef.value` | Identifiant de la gare : `STIF:StopArea:SP:473109:` (Maisons-Laffitte) |
| `LineRef.value` | Identifiant de la ligne : `STIF:Line::C01742:` (RER A) |
| `DestinationName` | Nom de la destination du train |
| `DestinationDisplay` | Destination affichée |
| `ExpectedDepartureTime` | Heure de départ estimée à Maisons-Laffitte |
| `DeparturePlatformName` | Quai de départ |

## Installation sur Raspberry Pi

Mettre à jour le système et installer les dépendances :

```bash
sudo apt update
sudo apt upgrade -y
sudo apt install git python3-venv python3-pip -y
sudo apt install libopenblas0 # HACK: install OpenBLAS to bypass numpy error
```

Cloner le dépôt du projet :

```bash
git clone https://github.com/PaulLemonnier/trafico-idfm.git
cd trafico-idfm
```

Créer et activer un environnement virtuel Python :

```bash
python3 -m venv .venv
source .venv/bin/activate #for Linux
source .venv/Scripts/activate #for Windows
```

Installer les dépendances Python :

```bash
pip install -e .
```
