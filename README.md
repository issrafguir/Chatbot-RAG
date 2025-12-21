# Chatbot RAG Sémantique - Recherche Intelligente sur Conversations

Ce projet implémente un système RAG (Retrieval-Augmented Generation) qui comprend vraiment le **sens** des questions, pas juste les mots-clés. Il peut retrouver des conversations pertinentes même quand il n'y a aucun mot en commun !

## 🎯 Objectif du projet

Créer un chatbot intelligent capable de :

- **Comprendre** le sens réel des questions utilisateur
- **Rechercher** dans un corpus de conversations téléphoniques
- **Trouver** les bonnes réponses même sans mots-clés en commun
- **Fournir** des résultats précis avec scores de pertinence

## 🏗️ Architecture du système

```
Question utilisateur
    ↓
Transformation en vecteur (Gemini)
    ↓
Recherche dans PostgreSQL + pgvector
    ↓
Récupération des conversations pertinentes
    ↓
Affichage avec scores de similarité
```

## 💡 La magie de la recherche sémantique

**Exemple concret :**

❓ Question : *"La personne est en colère car elle attend depuis longtemps"*

✅ Le système trouve : *"ça fait trois heures que je patiente"*

🎯 **Aucun mot en commun**, mais le sens est identique !

## 🖥️ Technologies utilisées

- **Python** - Langage principal
- **Google Gemini** - Génération d'embeddings
- **PostgreSQL + pgvector** - Base de données vectorielle
- **Corpus** - Conversations téléphoniques universitaires

## ⚙️ Installation rapide

```bash
# Cloner le projet
git clone https://github.com/issrafguir/rag-semantic-chatbot.git
cd CHATBOT-RAG

# Installer les dépendances
pip install google-generativeai psycopg[binary]

# Lancer le système
python prototype.py
```

## 🚀 Fonctionnalités

✅ Recherche sémantique pure (comprend le sens)  
✅ Fonctionne même sans mots-clés communs  
✅ Scores de similarité pour chaque résultat  
✅ Optimisé pour le français oral  
✅ Base de données créée automatiquement  

## 📊 Exemples de recherche

### Test 1 : Émotion (colère)
**Question :** "La personne est en colère car elle attend"  
**Trouve :** "ça fait trois heures que je patiente"  
**Score :** 0.85

### Test 2 : Situation (échec)
**Question :** "L'étudiante a raté son année"  
**Trouve :** "je suis désespérée j'ai échoué mes examens"  
**Score :** 0.87

### Test 3 : Action (menace)
**Question :** "Le client menace de porter plainte"  
**Trouve :** "je vais contacter mon avocat"  
**Score :** 0.84

## 🔮 Améliorations futures

- [ ] Support multilingue
- [ ] API REST

---


