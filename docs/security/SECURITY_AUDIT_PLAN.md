# Plan d’audit et de sécurisation — box-client

**Important :** le rôle exact de ce dépôt n’est pas établi par le README disponible. Commencer par l’inventaire technique et fonctionnel; ne pas déduire son usage du seul nom du dépôt.

## Étape 0 — Inventaire
- Identifier langage, framework, points d’entrée, composants client/serveur, APIs, stockage, authentification, permissions, dépendances et cible de déploiement.
- Déterminer s’il s’agit d’un client mobile, web, desktop, SDK ou d’un service.
- Cartographier les flux de données, secrets, données personnelles et frontières de confiance.
- Identifier les fonctionnalités réellement implémentées avant de choisir les contrôles applicables.

## Contrôles à sélectionner selon les composants
- Authentification, sessions, rôles et autorisation de chaque opération.
- Secrets uniquement dans un coffre ou variables serveur; aucune clé privée dans le client.
- Validation des entrées et sorties, requêtes paramétrées, prévention injection et IDOR.
- TLS/HTTPS pour tout trafic réseau; validation certificats et protection contre le rejeu selon le protocole.
- Rate limiting côté service, quotas et protections anti-abus.
- Stockage local sécurisé, permissions minimales et protection des fichiers si client mobile/desktop.
- XSS, CSP, CORS, cookies et CSRF uniquement si surfaces web concernées.
- Uploads, paiements et webhooks uniquement s’ils existent réellement.
- Logs expurgés, monitoring, scan secrets/historique Git, dépendances et configuration de production.

## Tests et livrables
Fournir un threat model, matrice des surfaces applicables/non applicables, constats P0–P3 avec preuves, tests automatisés, corrections isolées en PR et rapport final. Ne jamais qualifier un contrôle de validé sans test.

## Garde-fous
Ne pas réécrire le projet, supprimer des fonctionnalités ou inventer une architecture. Aucun changement de comportement ou déploiement sans tests de non-régression.
