# 🛡️ Cyber Threat Detection System

## 🎯 Objectif
Système de détection d'intrusions et d'attaques réseau en temps réel utilisant le Machine Learning.

## 📁 Structure du Projet

cyber-threat-detection/
├── src/
│ ├── data/ # Traitement des données
│ ├── models/ # Modèles ML
│ ├── api/ # API FastAPI
│ ├── dashboard/ # Dashboard Streamlit
│ └── utils/ # Utilitaires
├── data/ # Datasets
├── models/ # Modèles sauvegardés
├── notebooks/ # Jupyter notebooks d'exploration
├── tests/ # Tests unitaires
├── config/ # Configuration
└── logs/ # Logs d'application

text

## 🚀 Installation

```bash
# 1. Cloner le repository
git clone [votre-repo-url]
cd cyber-threat-detection

# 2. Créer un environnement virtuel
python -m venv venv
source venv/bin/activate  # Sur Windows: venv\Scripts\activate

# 3. Installer les dépendances
pip install -r requirements.txt

# 4. Configurer les variables d'environnement
cp .env.example .env
# Éditer .env avec vos configurations