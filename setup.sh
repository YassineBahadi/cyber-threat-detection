#!/bin/bash
# setup.sh - Script d'initialisation du projet

echo "🚀 Initialisation du projet Cyber Threat Detection..."

# Créer l'environnement virtuel
echo "📦 Création de l'environnement virtuel..."
python3 -m venv venv

# Activer l'environnement virtuel
source venv/bin/activate

# Installer les dépendances
echo "📚 Installation des dépendances..."
pip install --upgrade pip
pip install -r requirements.txt

# Créer les dossiers nécessaires
echo "📁 Création des dossiers..."
mkdir -p data/raw data/processed logs models/saved

# Copier le fichier d'environnement
cp .env.example .env

# Initialiser Git
echo "🔧 Initialisation de Git..."
git init
git add .
git commit -m "Initial commit: Project structure"

echo "✅ Initialisation terminée!"
echo ""
echo "Prochaines étapes:"
echo "1. Éditer le fichier .env avec vos configurations"
echo "2. Télécharger le dataset: python src/data/download_dataset.py"
echo "3. Lancer le pipeline de données: python src/data/data_pipeline.py"
echo "4. Entraîner le modèle: python src/models/train_model.py"