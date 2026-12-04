# Contrôles du package — 4 décembre 2026

## Effectués

- `plugin.json` analysé comme JSON et validé contre le schéma Agent Plugins
  `1.0.0` téléchargé à sa source officielle.
- Métadonnées contrôlées : titre, sous-titre de 30 caractères, description,
  catégorie `Productivity`, URLs HTTPS, couleurs et trois exemples de demandes.
- Tous les pays disponibles (`countries: []`) et aucune opération commerciale
  (`commerce: false`), conformément aux choix du créateur.
- Configuration HTTP distante et OAuth DCR, scope `mcp:use`, sans secret.
- Frontmatter des quatre skills analysé avec des parseurs YAML, noms et descriptions
  vérifiés. Les dépendances MCP de `manage-relationships`, `design-templates`
  et `personal-brain` sont analysées et correspondent à la connexion `monica`.
- Icônes PNG carrées de 512 × 512, sous 5 Mio, examinées visuellement en clair
  et en sombre. Le panda provient du logo existant dans le dépôt Erica.
- Cinq scénarios positifs et trois négatifs, avec préconditions et résultats
  attendus. Il s'agit de scénarios rédigés, pas de tests déclarés réussis.
- ZIP rouvert après création : composants des quatre skills, modèles de notes et icônes attendus, intégrité vérifiée et
  octets identiques aux sources. Pas de fichiers cachés, bindings privés,
  hooks, mots de passe, jetons ou dépendances dans l'archive.
- Source locale Erica inspectée : 242 outils enregistrés, chacun avec les trois
  annotations booléennes. PR 601 fusionnée. Ceci ne vérifie pas leur version
  actuellement déployée ni leur approbation dans le portail.

Les quatre pages publiques et la découverte OAuth ont été contrôlées dans ce
chat le 4 décembre 2026. La connexion depuis ChatGPT avait été confirmée par
le créateur dans une session précédente ; elle n'a pas été rejouée ici.

## Limite du schéma MCP publié

Le schéma public MCP `1.0.0`, téléchargé le 4 décembre, rejette les objets
`extensions` au niveau des serveurs. La documentation OpenAI actuelle demande
pourtant de placer OAuth sous `mcpServers.<nom>.extensions.com.openai.auth`.
Cette configuration documentée est conservée dans le package.

La projection de transport, sans cet objet spécifique à OpenAI, passe le schéma
public. Les champs OAuth sont contrôlés séparément selon la documentation.
Ce contrôle partiel ne constitue donc pas une validation intégrale de
`mcp.json` par le schéma public, ni une validation par le portail OpenAI.
Tout diagnostic du portail devra être traité avant la soumission.

Les schémas récupérés et le script de contrôle optionnel sont dans
`validation/`, hors du ZIP. Pour répéter le contrôle avec les bibliothèques
Python `jsonschema` et `PyYAML` disponibles :

```sh
python3 validation/validate.py
```

La reconstruction courante utilise seulement la bibliothèque standard :

```sh
python3 build.py
```

## Non effectués

- Connexion au compte test et exécution des huit scénarios dans ChatGPT.
- Vérification de lecture et du contenu vidéo : lien fourni le 4 décembre 2026
  et intégré au manifeste (https://youtu.be/VGLVnYKr_Ck), mais ouverture par
  l’outil web impossible et accès réseau shell indisponible.
- Installation du skill dans une connexion de développement.
- Évaluation comportementale de la nouvelle skill de relations dans ChatGPT,
  notamment les cas décrits dans `REVIEW.md`.
- Évaluation comportementale de `design-templates` dans ChatGPT : la validation
  de structure ne prouve pas la qualité des propositions ni le succès des écritures.
- Évaluation comportementale de `personal-brain`, notamment conservation du
  contenu lors d'une mise à jour, provenance des faits et historique des décisions.
- Téléversement, scan, challenge de domaine, attestations ou revue du portail.
- Envoi en revue et publication.

Le ZIP est un **brouillon de préparation**, pas une release prête à soumettre.

## Sources de format

- <https://agent-plugins.org/schemas/1.0.0/plugin.schema.json>
- <https://agent-plugins.org/schemas/1.0.0/mcp.schema.json>
- <https://developers.openai.com/plugins/build/plugins#configure-mcp-authentication>
- <https://developers.openai.com/plugins/deploy/submission>

## Correction OAuth du 4 décembre 2026

Le portail exige authorizationUrl et tokenUrl explicites. Ajout des deux URL
dans mcp.json après vérification du document de découverte OAuth public en
production : /oauth/authorize et /oauth/token sur https://my.monicahq.com.
Le mode DCR et le scope mcp:use sont conservés. Le ZIP corrigé doit encore
être chargé et vérifié dans le portail.

Le portail exige également registrationUrl pour DCR. Ajout de
https://my.monicahq.com/oauth/register, confirmé dans la découverte publique
le 4 décembre 2026. Les trois URL OAuth sont maintenant explicites.
