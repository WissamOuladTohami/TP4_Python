# Exercice 1 – Polymorphisme en Python
---
### Objectif pédagogique

Explorer le polymorphisme en Python à travers l'utilisation d'interfaces communes et de substitutions dynamiques.
Ce TP montre comment plusieurs classes peuvent partager une même interface et être utilisées de façon interchangeable.
---

### Description

Classe abstraite / interface : Animal avec une méthode parler().

Sous-classes : Chien et Chat implémentent parler() avec leur propre comportement.

Fonction utilitaire : faire_parler(animal) accepte n’importe quelle instance d’Animal et appelle sa méthode parler().
---


### Exemple d’utilisation

Créer une liste d’animaux (Chien, Chat, etc.)

Parcourir la liste et faire parler chaque animal via faire_parler()

---

### Résultat attendu

<img width="1408" height="322" alt="EX1" src="https://github.com/user-attachments/assets/c77f2bd9-6c27-4581-89a3-eeff094e6942" />

---

# Exercice 2 – Polymorphisme et hiérarchie de formes
---

### Objectif pédagogique

Approfondir le polymorphisme en Python en créant une hiérarchie de formes capables de calculer leur aire via une interface commune.  
L’activité fait intervenir une classe abstraite, plusieurs spécialisations, et l’utilisation de collections hétérogènes.

---

### Description

Classe abstraite / interface : Forme avec une méthode `aire()` et une méthode `__str__()` pour affichage.

Sous-classes : Cercle, Rectangle, Triangle implémentent `aire()` avec leur propre calcul.

Fonction utilitaire : la liste de formes peut être parcourue, et `print(f)` appelle automatiquement la bonne implémentation de `aire()` grâce au polymorphisme.

---

### Exemple d’utilisation

Créer une liste de formes :

- Cercle(3)  
- Rectangle(4, 5)  
- Triangle(6, 2)

Parcourir la liste et afficher chaque forme via `print(f)`.

---

### Résultat attendu

<img width="1446" height="301" alt="EX2" src="https://github.com/user-attachments/assets/a4fef946-c5c6-4f9e-828f-4b6b571ee322" />

---

# Exercice 3 – Polymorphisme et paiements

---

### Objectif pédagogique

Concevoir une interface commune à plusieurs modes de paiement.  
Appliquer le principe de substitution : un même appel `payer()` déclenche le comportement approprié selon la sous-classe.  
Manipuler une collection hétérogène d’objets et mesurer la souplesse du polymorphisme.

---

### Description

- **Classe abstraite / interface** : `Paiement` avec un attribut protégé `_montant` et une méthode abstraite `payer()` qui retourne une chaîne de confirmation.  
- **Sous-classes** :
  - `CarteBancaire` : numéro et CVV  
  - `PayPal` : email et token d’API  
  - `Crypto` : identifiant de portefeuille et réseau (BTC, ETH…)  

- **Fonction utilitaire** : `traiter_paiements(liste)` parcourt la liste d’objets et appelle `payer()` sur chacun.  
- Les objets sont traités de façon interchangeable grâce au polymorphisme.  
- **Contraintes** :
  - Pas d’utilisation de `isinstance()` dans `traiter_paiements`.  
  - Vérification simple des données (montant positif, format numéro de carte simplifié, etc.)  
  - Respect de la visibilité des attributs (_protégé).

---

### Exemple d’utilisation

- Créer au moins deux instances de chaque type de paiement.  
- Les stocker dans une seule liste.  
- Appeler `traiter_paiements()` pour afficher les confirmations de paiement.

---

### Résultat attendu 

<img width="1442" height="366" alt="EX3" src="https://github.com/user-attachments/assets/89d00412-32df-4707-8d92-78b54779943a" />




