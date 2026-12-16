# Dans ma bulle — site internet

Site statique (HTML / CSS / JavaScript), avec génération de pages à partir d'un **header et d'un footer partagés**, sans framework et sans installation de dépendances.

## Où modifier le site ?

| Fichier / dossier | Rôle |
| --- | --- |
| `src/partials/header.html` | Menu commun à toutes les pages (liens et bouton hamburger) |
| `src/partials/footer.html` | Pied de page, réseaux sociaux et bouton fixe « Prendre RDV » |
| `src/pages/*.html` | **Sources des 11 pages**, y compris leurs textes, images et SEO |
| `asset/css/header.css` | Apparence et responsive du menu (hamburger jusqu'à 1 500 px) |
| `asset/css/footer.css` | Apparence du footer et du bouton RDV |
| `asset/css/style.css` | Couleurs, sections, composants visuels et styles des pages |
| `asset/js/app.js` | Ouverture et fermeture du menu (clic, clavier et redimensionnement) |
| `asset/img/` | Toutes les images originales, conservées |
| `build.py` | Génère les HTML publics à la racine du projet |

Les fichiers `index.html`, `contact.html`, etc. **à la racine** sont les versions générées pour l'hébergement, pas les fichiers à modifier directement.

## Modifier une page (ou le menu commun)

1. Dans VS Code, éditer `src/pages/nom-de-la-page.html`, ou `src/partials/header.html`, ou `src/partials/footer.html`.
2. Dans le terminal, à la racine du projet, exécuter :

   ```bash
   python build.py
   ```

   Sur Windows, si la commande `python` n'est pas reconnue, utiliser `py build.py`.
3. Prévisualiser le site avec l'extension **Live Server** de VS Code, ou via :

   ```bash
   python -m http.server 8000
   ```

   Puis ouvrir http://localhost:8000/.
4. Avant de publier :

   ```bash
   python -m unittest discover -s tests
   git status
   git add .
   git commit -m "Amelioration responsive et composants communs"
   git push
   ```

   Les fichiers HTML générés à la racine doivent être inclus dans le commit, car GitHub Pages peut les servir directement. Ne pas modifier le dossier `.git` de ton dépôt actuel.

## Fonctionnement de la génération

`<!-- @include header -->` et `<!-- @include footer -->` sont des repères dans les fichiers de `src/pages`. `build.py` les remplace par les contenus des composants partagés et ajoute automatiquement la classe `active` / `aria-current="page"` au lien de la page. Le résultat est du **HTML standard**, sans chargement asynchrone du menu : compatible avec les pages statiques et les moteurs de recherche.

## Modifications techniques (novembre 2026)

- Menu compact sur téléphone, tablette et ordinateurs portables jusqu'à 1 500 px au lieu de 768 px.
- Menu clavier/accessibilité : `aria-expanded`, Échap pour fermer, indicateur de page active et focus visible.
- Header et footer uniques, même menu et mêmes liens sociaux sur toutes les pages.
- CSS de navigation et de footer déplacé dans des fichiers dédiés ; retrait des anciens styles contradictoires.
- Correction de deux éléments `<main>` imbriqués sur l'accueil ; une seule zone principale par page.
- FAQ tactile et accessible au clavier via `<details>` / `<summary>` ; réponses intégralement conservées.
- Limitation des débordements des cartes tarifaires et des cartes de témoignages sur les petits écrans.
- `loading="lazy"` pour les images sous l'en-tête, sans modification des images elles-mêmes.
- Déduplication du `viewport`/`canonical` de l'accueil, correction des anciennes adresses Open Graph et ajout de la balise canonique manquante sur Tarifs.
- Respect de `prefers-reduced-motion` pour les personnes préférant moins d'animations.

## Ce qui n'a PAS été modifié

Les textes, tarifs, informations pratiques, liens dans le contenu des pages, photos et ressources originales sont conservés. Le footer est volontairement uniformisé à partir des réseaux déjà présents sur le site ; l'année « © 2025 » a été conservée, à actualiser si souhaité. Les fichiers `CNAME`, `robots.txt`, `sitemap.xml` et la vérification Google sont inchangés.

## Vérifications restantes recommandées

Le contrôle automatisé de la structure et du contenu a été réalisé, mais **un examen visuel dans le navigateur et sur un vrai smartphone reste indispensable** avant publication. Tester les largeurs 320, 375, 768, 1024, 1280, 1366, 1440, 1500, 1536 et 1920 px ; vérifier le menu ouvert, la FAQ, la galerie, les cartes et le bouton RDV. Plusieurs photos sources dépassent 3 à 5 Mo ; l'optimisation WebP/AVIF serait le prochain chantier de performance, sans suppression des originaux.
