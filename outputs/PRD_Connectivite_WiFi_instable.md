# Feature Brief — Connectivité Wi-Fi instable

## Problème utilisateur
Une part significative des utilisateurs (7 retours sur 20, dont 4 power users) signale des déconnexions Wi-Fi récurrentes, en particulier après un changement de box internet ou une coupure de courant. Le miroir nécessite alors un redémarrage manuel, ce qui casse l'expérience "sans friction" attendue d'un objet connecté du quotidien.

## Pourquoi maintenant (preuves issues des retours)
- C'est le thème le plus fréquent de notre échantillon de feedback (35 % des retours).
- Il touche en priorité les power users, nos utilisateurs les plus engagés et les plus susceptibles de recommander le produit.
- Le sentiment associé est unanimement négatif — contrairement aux demandes de fonctionnalités (rappels santé), qui restent positives malgré leur absence.
- Plusieurs retours mentionnent une dégradation après un événement externe (changement de box, coupure de courant), ce qui suggère un problème de reconnexion automatique plutôt qu'un problème de portée Wi-Fi.

## Proposition de solution (pistes à challenger en discovery)
1. **Reconnexion automatique renforcée** : implémenter une logique de retry progressif (backoff) après une perte de signal, sans intervention utilisateur.
   - *Trade-off* : nécessite des tests approfondis sur differents routeurs/box, risque de complexité technique plus élevé que prévu.
2. **Diagnostic Wi-Fi intégré dans l'app** : afficher un indicateur de qualité de connexion et un bouton "Réparer ma connexion" guidé.
   - *Trade-off* : traite le symptôme plus que la cause, mais rapide à livrer et rassurant pour l'utilisateur en attendant le correctif structurel.
3. **Mode hors-ligne partiel** : permettre au miroir de conserver certaines fonctions (heure, derniers widgets) même sans Wi-Fi.
   - *Trade-off* : valeur perçue forte, mais effort de développement plus important et perimetre fonctionnel à redéfinir.

## Critères d'acceptation
- Le miroir se reconnecte automatiquement dans les 60 secondes suivant le retour du réseau, sans action utilisateur, dans 95 % des cas testés.
- L'application affiche un statut de connexion clair (connecté / reconnexion en cours / déconnecté).
- Aucune régression sur les autres fonctionnalités lors des tests de reconnexion après coupure de courant.
- Le taux de tickets support liés au Wi-Fi diminue d'au moins 30 % dans le mois suivant la mise en production.

## Risques / Questions ouvertes
- A-t-on des données techniques (logs) pour confirmer si le problème vient du firmware, du driver Wi-Fi ou du DNS/box utilisateur ?
- Le problème est-il uniformément réparti sur tous les modèles de routeur, ou concentré sur certains (Freebox, Livebox, etc.) ?
- Faut-il prioriser le correctif structurel (reconnexion auto) avant ou après la solution de contournement (diagnostic + mode hors-ligne) ?
