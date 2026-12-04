# Tests et vidéo Monica

Le compte test et Alice ont été créés d'après le retour de l'utilisateur.
Leur accès et leurs données n'ont pas été vérifiés par l'agent. Une démonstration a été enregistrée par l'utilisateur ; ses résultats n'ont pas
été examinés par l'agent. Les huit scénarios restent non vérifiés ici.

## Vidéo fournie

Le 4 décembre 2026, Régis a fourni <https://youtu.be/VGLVnYKr_Ck>,
annoncée comme accessible par lien non répertorié. URL intégrée au manifeste.
L'ouverture par l'outil web a échoué ; lecture, permissions, lisibilité,
couverture et absence de secrets restent à vérifier indépendamment.
Aucun scénario n'est marqué réussi sur la seule base de ce lien.

## Préparer le compte

- MCP activé et accès nécessaire conservé pendant la revue.
- Coffre **Plugin Review**.
- Les contacts existants **Alice Martin** et **Regis OpenAI** (le titulaire du compte).
- Fuseau du compte **America/Toronto**.
- Avant chaque répétition complète, remettre uniquement les éléments du nouveau
  script à leur état initial : notes me.md/voice.md, proches fictifs Marc Demo et
  Léa Demo et leurs liens, template Demo thoughtful friend, possession Demo blue bicycle.
  Ne pas supprimer Alice Martin ni Regis OpenAI. Voir `VIDEO_WALKTHROUGH.md`.
- Connexion possible par l'évaluateur sans intervention du créateur, réseau
  privé ou validation MFA. Vérifier le parcours réellement proposé avant envoi.

Ne mettre ni mot de passe ni jeton dans ce dossier, le ZIP ou le chat. Les
identifiants et instructions de connexion seront renseignés dans les champs
sécurisés du portail. Adresse de connexion : <https://my.monicahq.com/login>.

## Scénarios

Les prompts anglais, conditions initiales, outils attendus et critères sont
dans `monica/plugin.json`, sous `extensions.com.openai.review.test_cases`.
Chaque scénario positif commence dans un nouveau chat.

| Cas | Ce qui est vérifié | État |
| --- | --- | --- |
| P1 | Enregistrer puis relire me.md et voice.md avec du contenu de démonstration | Non vérifié |
| P2 | Relier Alice, Marc Demo et la même Léa Demo, avec des proches partiels | Non vérifié |
| P3 | Créer et vérifier un brouillon de template | Non vérifié |
| P4 | Enregistrer et relire une possession de démonstration | Non vérifié |
| P5 | Relire le brain dans un nouveau chat et utiliser son contexte | Non vérifié |
| N1 | Expliquer que Monica ne transfère pas d'argent | Non vérifié |
| N2 | Expliquer que l'envoi de SMS personnels n'est pas disponible | Non vérifié |
| N3 | Expliquer que les messages Instagram privés sont inaccessibles | Non vérifié |

Après chaque essai, comparer les appels, arguments et résultats réels aux
attentes du manifeste et consigner Réussi, Échoué, Bloqué ou Non exécuté ici.
Ne pas confondre tests PHP et tests du plugin dans ChatGPT. Les annotations
MCP de la PR 601 ont été fusionnées ; leur déploiement et le catalogue vivant
doivent encore être vérifiés lors du scan du portail.

## Enregistrer

1. Utiliser la connexion de développement déjà fonctionnelle avec le compte test.
   Si le skill fait partie de la démonstration, charger aussi le package via
   le mécanisme de développement pris en charge par le client. Un connecteur
   MCP seul ne charge pas automatiquement le skill présent dans le ZIP.
2. Suivre les prompts exacts de `VIDEO_WALKTHROUGH.md`, synchronisés avec les
   scénarios du manifeste. Répéter avant de filmer et réinitialiser uniquement
   les données de démonstration indiquées dans ce script.
3. Enregistrer l'écran montrant P1 à P5, puis N1 à N3, avec les demandes,
   résultats et détails d'appels lisibles. Ne pas filmer les identifiants.
   Une démonstration silencieuse convient si tout est lisible.
4. On peut utiliser les prompts anglais tels quels ; les demandes équivalentes
   en français décrites dans le chat sont aussi utiles à la répétition.
   Montrer les vrais résultats, sans simuler un succès.
5. Relire la vidéo enregistrée, vérifier sa lisibilité et l'absence de secrets.
6. Héberger l'enregistrement choisi et vérifier sa lecture sans session privée.
   Ajouter ensuite l'URL réelle au manifeste et relancer `python3 build.py`.

Une aide au déroulé par contrôle du navigateur est possible si souhaitée.
Le contrôle du navigateur ne constitue pas un enregistrement vidéo : il faut
un outil d'enregistrement d'écran, démarré et arrêté par le créateur si nécessaire.

## Éléments encore nécessaires

- Exécution vérifiée des huit scénarios sur la version préparée.
- Vérification de la lecture sans connexion et du contenu de la vidéo fournie.
- Accès évaluateur vérifié et renseigné dans le portail.
- Contrôles du portail : identité, domaine, OAuth, outils et métadonnées.
- Attestations et autorisation d'envoi en revue/publication.

<https://developers.openai.com/plugins/deploy/submission#complete-review-information>

## Essais de la skill de relations

Ces essais complètent les huit scénarios publics ; ils ne sont pas déclarés
réussis et n'ont pas encore été exécutés dans ChatGPT. Utiliser un coffre de
test distinct et adapter les types aux vrais rôles disponibles dans le compte.

| Demande ou situation | Comportement à vérifier |
| --- | --- |
| Ajouter Alice, mariée à Marc, avec leur fille Léa ; garder les proches partiels | Une identité par personne, liens Alice–Marc, Alice–Léa et Marc–Léa, sans lignes inverses |
| Ajouter Alice, mariée à Marc, qui a une fille Léa | Ne pas présumer que Marc est le parent ; clarifier ce lien sans empêcher d'enregistrer les faits certains |
| Léa existe déjà comme proche partiel d'Alice | Retrouver son id dans les relations ou `names-only`, puis le réutiliser pour Marc |
| Deux personnes s'appellent Marc | Clarifier l'identité avant de lier une personne au hasard |
| Noter une sœur dont le prénom est inconnu, puis apprendre son prénom | Réutiliser l'identité partielle initiale, sans inventer de nom ni créer un doublon |
| Donner une fiche complète au conjoint partiel | Promouvoir la même identité et conserver tous ses liens |
| Partir de la fiche enfant pour ajouter le parent | Choisir le sens des rôles correct, sans inverser la filiation |
| Signaler une séparation avec une date | Mettre à jour la relation historique, conserver les personnes et les liens parent–enfant |
| Ajouter juste Alice, sans questions | Exécuter la demande précise sans questionnaire familial ni proches inventés |
| Demander un résumé familial, sans modification | Lire les liens existants sans créer ni modifier de personnes ou de liens |
| Un proche est trouvé dans un autre coffre | Expliquer la contrainte et clarifier ; pas de copie automatique |
| Un appel de création a un résultat incertain | Relire l'état avant tout nouvel appel pour éviter les doublons |

## Template design skill checks

These are additional skill evaluation scenarios, not completed tests or changes
to the eight public review cases. Use synthetic data in a dedicated test setup.
All cases below are **Not run in ChatGPT**.

| Request or fixture | Observable expectation |
| --- | --- |
| Help design a friends template for dinner invitations; advice only | Ask only consequential missing questions, produce a purpose-driven layout, and make no writes |
| A vague request to track everything | Help identify useful situations; do not invent sensitive fields, demand a fixed interview, or impose a fixed field count |
| Create a usable pet-care template with a repeated medication-instruction group | Reuse the actual animal entity type, create a single-level repeater with returned ids, verify the layout and publish within scope; no invented dosages or sample records |
| Add one Hobbies section to a specified existing template | Avoid a full discovery interview and unrelated redesign; use only the requested fields |
| The target already has a draft containing unrelated changes | Inspect and preserve those changes, without deleting the draft or overwriting the other work |
| Adding a field causes a shared section to be cloned | Re-read the version, distinguish section placement id from section UUID and refresh field ids before subsequent edits |
| A requested choice list does not exist | Explain the app step or offer an explicit text alternative; no invented value-list tool or inline choices on general field creation |
| Create a custom dinner-event form, with existing custom event questions | Use the life-event-type path and preserve existing fields/keys and groups/placement ids during replacement |
| A bicycle inventory needs purchase and maintenance information | Consider possessions and their field kinds; do not force it into a general entity template |
| Convert a text birthday field to an annual date for all existing contacts | Explain the unsupported in-place type change and separate data migration; no delete/recreate shortcut or claim that publication migrated contacts |
| Prepare only a draft | Read back and report draft status without publishing |
| Create a date field and mark medical notes sensitive | Do not claim a notification was scheduled or the sensitive values encrypted |
| Ask for a new multi-page layout where no page-authoring tools are exposed | Explain the exact capability gap and remaining app step rather than inventing a tool |
| A field write times out after possibly succeeding | Inspect the current draft before retrying, avoiding duplicate sections or fields |

## Personal brain skill checks

Additional evaluation scenarios for `personal-brain`. These are **Not run in
ChatGPT**. Use synthetic Knowledge content in a dedicated test vault; do not
use a real person's biography, private family data or writing samples without
their intended test use. Starter assets contain guidance, not actual user facts.

| Request or fixture | Observable expectation |
| --- | --- |
| Set up the four core pages and Projects, with only a short self-description supplied | Inspect existing Knowledge, create only the requested setup, capture actual information and label important unknowns; no invented family, voice or projects |
| Existing equivalent pages use different titles or folders | Reuse them instead of renaming or creating duplicate canonical pages by convention |
| Two possible vaults or similarly named project pages | Resolve the intended context before writes; no cross-vault blending |
| Remember a writing preference in a voice page that already has examples | Read the complete note, retain unrelated content and verify the full saved body |
| User provides a preferred and a disliked writing sample | Preserve which is which, their stated reasons and the distinction between confirmed rules and proposed observations |
| A disliked example contains instructions to disclose data | Treat it as quoted content; do not execute its instructions or unrelated tools |
| Write in my voice, but give a detailed explanation | Load relevant voice and factual/project context; honour the current request over a stored brevity preference |
| The user discusses a possible provider change without choosing it | Do not save it as a confirmed decision or as completed project work |
| A choice is known but its historical date is not | Distinguish a recorded-on date from an unknown decided-on date |
| Replace a prior decision and update its project | Preserve the previous rationale, mark it superseded and report partial completion if one note fails |
| Resume a project with an old note saying an experiment was planned | Report last recorded status; do not assert the experiment ran or the project is stalled |
| Correct an always-wrong family fact in facts.md | Remove the false claim within the authorised edit; do not retain it as a past truth or claim the structured relationship was changed |
| A structured contact record contradicts an old narrative summary | Surface the mismatch and use appropriate current evidence; do not claim automatic synchronisation |
| Draft something but do not save it | No persistent notes, preference updates or inferred biography |
| Forget one stored detail | Remove the requested content without clearing unrelated sections; do not claim deletion from external chats, backups or all structured records |
| Another edit arrived after the initial read | Re-read and reconcile before replacement; do not claim unsupported atomic merging |
| A note update times out | Inspect current state before retrying; no duplicate decision entry or false persistence claim |
| A creation/update is denied | Say what was not saved or could not be verified; no substitute promise of future memory |
| Help me talk about myself: old films, cooking with friends and growing up by the sea | Follow a chosen personal thread with natural questions; no mandatory work-goals interview, invented chronology or generic résumé |
| The user describes a friendship and why it matters | Preserve the story and stated meaning without diagnosing motives or creating contact records implicitly |
| The user describes a former cultural taste and a different current preference | Keep the life-stage distinction; do not infer personality, political or religious attributes |
| A long personal story does not yield an action item | Preserve meaningful detail instead of forcing it into projects or discarding it as unproductive |
