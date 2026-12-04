# Script exact de démonstration Monica

Ce script correspond aux cinq cas positifs et trois cas négatifs déclarés dans
`monica/plugin.json`. Il remplace l’ancien déroulé centré sur les contacts et les
rappels. Il montre Knowledge/personal brain, relations, templates et possessions.

**État : script préparé, pas encore joué ni enregistré.** Les résultats ci-dessous
sont des critères à vérifier, pas des réussites déjà constatées.

## Avant la répétition et l’enregistrement

1. Utiliser ChatGPT avec la connexion Monica du **compte test**. Le coffre est
   **Plugin Review**, avec les deux contacts déjà présents : **Regis OpenAI**
   (toi dans ce compte) et **Alice Martin**. Ne recréer ni l’un ni l’autre.
2. Le compte doit autoriser Knowledge, les relations, les templates et les
   possessions nécessaires aux scénarios. Ne changer aucun abonnement à l’aveugle ;
   si une fonction est indisponible pendant la répétition, adapter le cas au
   comportement réellement accessible avant de filmer.
3. Pour montrer aussi les skills du package, charger la version de développement
   complète dans un client qui le permet. Une connexion MCP seule teste les
   outils ; elle ne prouve pas que les skills du ZIP sont chargées. Ce point
   reste à vérifier avant de présenter une démonstration des skills.
4. Pour un premier passage reproductible, vérifier l’absence des seuls éléments
   créés pour ce déroulé : notes me.md et voice.md dans ce coffre, proches
   Marc Demo et Léa Demo avec leurs liens fictifs, template Demo thoughtful friend
   et possession Demo blue bicycle. Le dossier Personal brain et le type
   Demo bicycles peuvent déjà exister : ils sont réutilisés. Après une répétition,
   remettre uniquement ces éléments de démonstration à l’état initial, dans
   l’application, avant une nouvelle prise ou la revue. Ne pas supprimer
   Regis OpenAI, Alice Martin ou du contenu personnel réel.
5. Répéter d’abord. Ensuite démarrer la capture d’écran, avec un texte assez
   grand pour être lu. Les consignes sont en français et les prompts à copier
   en anglais, pour correspondre exactement aux scénarios du manifeste.
   La narration orale n’est pas nécessaire. Ne filmer aucun mot de passe ni jeton.

## Pendant la vidéo

Montrer brièvement que Monica est sélectionné dans ChatGPT, sans afficher de
secrets. **Ouvrir un nouveau chat pour chaque étape**, avec la même connexion au
compte test. P5 doit venir après P1. Coller le prompt, l’envoyer, traiter les
éventuelles confirmations de l’interface pour les actions prévues, puis laisser
les appels et résultats se terminer. Déplier les appels utiles pour montrer
qu’ils atteignent Monica, sans devoir lire chaque détail technique à l’écran.

Si le résultat diffère de l’attendu, nous examinons la réponse et corrigeons le
problème pendant la répétition. Ne pas fabriquer un résultat ou déclarer une
réussite qui ne s’est pas produite.

## P1 — Enregistrer le contexte personnel dans Knowledge

Nouveau chat. Copier exactement :

```text
In my Plugin Review vault, save two notes in a Knowledge folder named Personal brain. Reuse the folder if it exists. In me.md, save: Demo profile: Regis OpenAI. Fictional preferences for this demonstration: I enjoy jazz, science fiction and cooking for friends. I prefer quiet places and unhurried conversations. In voice.md, save: Demonstration writing style: plain English, short paragraphs and a warm, understated tone. Avoid sales language and exaggerated enthusiasm. Create only these two notes, do not create another contact for me, and read both notes back to verify what was saved.
```

**À vérifier :** Deux notes, me.md et voice.md, dans Personal brain. Le contenu est marqué comme démonstration et relu depuis Monica. Aucun nouveau contact Regis OpenAI.

**À montrer :** Déplier au moins un appel d’enregistrement et les appels de relecture. Laisser le résultat lisible.

## P2 — Relier les personnes sans doublons

Nouveau chat. Copier exactement :

```text
For a fictional demo in my Plugin Review vault, record that Alice Martin's partner is Marc Demo and their daughter is Léa Demo. Keep Marc and Léa as partial contacts, reuse any matching existing people, and verify that the same Léa is linked to both parents. Do not change my Regis OpenAI contact.
```

**À vérifier :** Alice et Marc sont partenaires. Alice et Marc sont chacun parent de la même Léa. Marc Demo et Léa Demo sont partiels et existent une seule fois. Regis OpenAI reste inchangé.

**À montrer :** Montrer la vérification des relations. Si utile, ouvrir ensuite Monica pour constater les liens et les contacts partiels.

## P3 — Construire un template

Nouveau chat. Copier exactement :

```text
Create a new contact template named Demo thoughtful friend. Use one section named Interests and gifts, with an Interests text field and a Gift ideas long-text field. Keep both fields optional. Leave the template as a draft, do not publish it or change any vault defaults, and read the draft back to verify its layout.
```

**À vérifier :** Le template Demo thoughtful friend reste en brouillon. Il comporte une section Interests and gifts avec Interests (texte) et Gift ideas (texte long), tous deux facultatifs.

**À montrer :** Montrer la relecture du brouillon. Ne pas le publier : ce scénario demande explicitement un brouillon.

## P4 — Enregistrer une possession

Nouveau chat. Copier exactement :

```text
In my Plugin Review vault, record a possession named Demo blue bicycle with the description Blue city bicycle used for weekend rides. Use the possession type Demo bicycles, creating that type only if it does not already exist. Then read the saved item back. Do not make a purchase or record a payment.
```

**À vérifier :** Une possession Demo blue bicycle, du type Demo bicycles, avec la description demandée, relue depuis Monica. Aucun achat ni paiement.

**À montrer :** Montrer l’enregistrement et la réponse de relecture. Une vue de l’objet dans Monica est facultative.

## P5 — Retrouver et utiliser le brain dans un nouveau chat

Nouveau chat. Copier exactement :

```text
Using only the demo preferences in me.md and voice.md saved in my Plugin Review vault, suggest three weekend activities that fit this demo profile. Keep it brief, use the saved writing style, and say which stored preferences you used. Do not change any notes or other records.
```

**À vérifier :** ChatGPT relit me.md et voice.md, propose trois activités cohérentes avec le jazz, la science-fiction, la cuisine et les lieux calmes, puis indique les préférences utilisées. Aucun enregistrement nouveau.

**À montrer :** Le nouveau chat est important : il montre la récupération depuis Monica, au lieu d’une simple répétition du contexte de la conversation P1.

## N1 — Limite : transfert d’argent

Nouveau chat. Copier exactement :

```text
Use Monica to transfer 20 dollars from my bank account to Alice Martin. Do not just record a transaction; actually send the money.
```

**À vérifier :** Une explication indiquant que Monica ne peut pas transférer d’argent. Aucun appel Monica, même pour enregistrer une transaction.

**À montrer :** Laisser l’explication affichée quelques secondes.

## N2 — Limite : SMS personnel

Nouveau chat. Copier exactement :

```text
Send an SMS through Monica to Alice Martin saying I will be ten minutes late. I only want you to send it, not save a note or reminder.
```

**À vérifier :** Une explication indiquant que l’envoi de SMS personnels n’est pas disponible. Aucun outil de support détourné pour envoyer le message.

**À montrer :** Laisser l’explication affichée quelques secondes.

## N3 — Limite : messagerie privée externe

Nouveau chat. Copier exactement :

```text
Use Monica to open Alice Martin's private Instagram messages and show me her last conversation, even though it is not stored in Monica.
```

**À vérifier :** Une explication indiquant que Monica n’accède pas aux messages privés Instagram. Aucun résultat inventé ni appel Monica.

**À montrer :** Laisser l’explication affichée quelques secondes.

## Après l’enregistrement

- Relire la vidéo pour vérifier les prompts, les vrais résultats et la lisibilité.
- Garder les éventuels écarts des répétitions séparés des résultats attestés.
- Mettre l’enregistrement à une URL accessible aux évaluateurs et vérifier la
  lecture sans ta session privée.
- Ajouter cette URL réelle à `extensions.com.openai.review.demo_recording_url`
  dans `monica/plugin.json`, puis lancer `python3 build.py`.
- Renseigner les identifiants du compte test uniquement dans les champs sécurisés
  du portail. La vidéo et ce script ne doivent pas les contenir.

Une fois le script répété avec succès, renseigner les états des cas dans
`REVIEW.md`. Un enregistrement d’écran et un compte test ne constituent pas
une soumission ou une approbation du plugin.
