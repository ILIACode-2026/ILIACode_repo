# Aero – Brique 6

Prototype Next.js et TypeScript avec Tailwind CSS, Lucide React et Framer Motion.
Les images et la police Inter sont locales. Le projet a été testé avec Node.js 24.

Depuis la racine du dépôt, lancez le serveur de développement.

```sh
cd brique6_platform/frontend
npm ci
npm run dev
```

Ouvrez http://localhost:3000. Les scripts appellent Node directement pour prendre
en charge les chemins Windows contenant une esperluette.

## Données de démonstration

Les exemples de conversation et les collections sont dans `src/data.ts`.
Le bouton + ouvre une conversation vide et le sourire rétablit la démo.
Utilisez les flèches du clavier ou cliquez sur les photos pour parcourir le carrousel.

Le sélecteur de modèle et les réactions sont locaux. Les messages saisis restent
dans la conversation active et disparaissent au changement de conversation ou
au rechargement. Pour les pièces jointes, seul le nom du fichier est affiché.
Aucune donnée n’est envoyée à un serveur et aucune réponse IA n’est générée.

## Vérification

- `npm run typecheck` vérifie les types.
- `npm run build` produit la version optimisée.
- `npm start` sert cette version sur le port 3000.

Les fonctionnalités à intégrer sont décrites dans [le cahier des charges](./A_LIRE_FRONTEND.txt).
