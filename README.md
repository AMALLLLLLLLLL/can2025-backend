# CAN 2025 Backend

Backend API pour la Coupe d'Afrique des Nations 2025 développé avec FastAPI.

## 🚀 Installation

1. **Cloner le projet**
```bash
git clone <votre-repo>
cd can2025-backend
```

2. **Créer un environnement virtuel**
```bash
python -m venv venv
```

3. **Activer l'environnement virtuel**
```bash
# Windows
venv\Scripts\activate

# Linux/Mac
source venv/bin/activate
```

4. **Installer les dépendances**
```bash
pip install -r requirements.txt
```

## 🏃‍♂️ Démarrage

### Option 1: Utiliser le script run.py
```bash
python run.py
```

### Option 2: Utiliser uvicorn directement
```bash
uvicorn src.main:app --host 0.0.0.0 --port 8000 --reload
```

Le serveur sera accessible sur `http://localhost:8000`

## 📚 API Endpoints

### 1. Récupérer tous les matchs
```
GET /api/matches
```

### 2. Récupérer les matchs du jour
```
GET /api/matches?date=today
```

### 3. Récupérer les matchs d'une date spécifique
```
GET /api/matches?date=2025-01-15
```

## 📖 Documentation

- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

## 🏗️ Structure du projet

```
can2025-backend/
├── src/
│   ├── main.py              # Point d'entrée FastAPI
│   ├── models/
│   │   ├── __init__.py
│   │   └── match.py         # Modèle Pydantic pour les matchs
│   └── services/
│       ├── __init__.py
│       └── match_service.py # Service pour récupérer les matchs
├── requirements.txt         # Dépendances Python
├── run.py                  # Script de démarrage
└── README.md              # Ce fichier
```

## 🔧 Technologies utilisées

- **FastAPI**: Framework web moderne et rapide
- **Pydantic**: Validation de données
- **httpx**: Client HTTP asynchrone
- **uvicorn**: Serveur ASGI

## 📝 Notes

- L'API récupère les données depuis l'API ESPN pour les matchs de la CAN 2025
- Les matchs sont triés par date
- Le statut des matchs peut être : "Live", "Upcoming", ou "Completed"
