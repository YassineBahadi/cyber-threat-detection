import yaml
from pathlib import Path
from typing import Any, Dict
import os
from dotenv import load_dotenv

load_dotenv()

class ConfigLoader:
    """Charge et gère la configuration du projet"""
    
    def __init__(self, config_path: str = "config/config.yaml"):
        self.config_path = Path(config_path)
        self.config = self._load_config()
        self._override_from_env()
    
    def _load_config(self) -> Dict[str, Any]:
        """Charge la configuration YAML"""
        with open(self.config_path, 'r') as f:
            return yaml.safe_load(f)
    
    def _override_from_env(self):
        """Surcharge les valeurs avec les variables d'environnement"""
        # Override database URL si présente
        if os.getenv('DATABASE_URL'):
            self.config['database']['url'] = os.getenv('DATABASE_URL')
        
        # Override API keys
        if os.getenv('API_SECRET_KEY'):
            self.config['security']['jwt_secret'] = os.getenv('API_SECRET_KEY')
    
    def get(self, key: str, default=None):
        """Récupère une valeur de configuration avec clé pointée (ex: 'model.type')"""
        keys = key.split('.')
        value = self.config
        try:
            for k in keys:
                value = value[k]
            return value
        except (KeyError, TypeError):
            return default
    
    def update(self, key: str, value: Any):
        """Met à jour une valeur de configuration"""
        keys = key.split('.')
        target = self.config
        for k in keys[:-1]:
            if k not in target:
                target[k] = {}
            target = target[k]
        target[keys[-1]] = value

# Instance globale
config = ConfigLoader()