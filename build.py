"""Construit les pages du site. Lancer : python3 build.py"""
import html, pathlib
BASE='https://petits-outils-fr.github.io/petit-outils/'
R=pathlib.Path(__file__).parent; e=html.escape
P=[
('annonce','verifier-annonce-occasion','Vérifier une annonce de moto ou voiture d’occasion','Colle le texte d’une annonce de moto ou de voiture : alertes, informations manquantes, frais à prévoir et questions à poser au vendeur.',
 [('Que regarder avant de se déplacer ?','Compare toujours trois choses : ce que l’annonce dit, ce qu’elle ne dit pas et ce que montrent les papiers. L’absence de factures ou de contrôle technique n’est pas une preuve de problème, mais c’est une question à poser avant de faire la route.'),
  ('Quels signes doivent alerter ?','Une demande d’argent avant la visite, un vendeur qui refuse d’envoyer la carte grise ou un prix très bas sans explication. Dans ces cas, ne verse rien.'),
  ('Limites de l’outil','Il repère des mots et des formules dans le texte. Il ne voit pas le véhicule et peut passer à côté d’une tournure inhabituelle.')]),
('cout','cout-reel-vehicule','Calculer le coût réel d’un véhicule par mois','Achat, revente, carburant, assurance et entretien : calcule le coût mensuel et le coût au kilomètre d’une moto ou d’une voiture.',
 [('Pourquoi compter la revente ?','La perte de valeur est souvent oubliée. Un véhicule acheté 7 000 € et revendu 5 000 € trois ans plus tard a coûté 2 000 € avant même de rouler.'),
  ('Comment réduire le coût au kilomètre ?','Les frais fixes, comme l’assurance, se répartissent sur les kilomètres parcourus. Peu rouler avec un véhicule cher donne donc un coût au kilomètre élevé.')]),
('plancher','prix-de-vente-minimum','Calculer le prix de vente minimum d’un objet','Achat, remise en état, port et commission : trouve le prix sous lequel tu perds de l’argent et juge une offre reçue.',
 [('Comment est fait le calcul ?','On additionne l’achat, la remise en état et le port, puis on ajoute le bénéfice voulu. Le total est divisé par la part qui reste après la commission.'),
  ('À quoi sert le prix sans perte ni gain ?','C’est ta limite en négociation. Au-dessous, chaque vente te coûte de l’argent.')]),
('vendre','rediger-annonce-de-vente','Rédiger une annonce de vente claire','Remplis quelques champs et obtiens un titre, un texte d’annonce honnête et la liste des photos à prendre.',
 [('Pourquoi citer les défauts ?','Un défaut annoncé évite un déplacement inutile et une négociation tendue sur place. Ajoute une photo en gros plan.'),
  ('Que mettre dans le titre ?','L’objet, le modèle exact et l’état. Ce sont les mots que l’acheteur tape dans la recherche.')]),
('marge','marge-produit-en-ligne','Calculer la marge d’un produit vendu en ligne','Calcule ce qu’il reste par vente après achat, port, frais de paiement, cotisations, retours et publicité.',
 [('Quelle publicité ne pas dépasser ?','C’est le montant qui reste après tous les autres frais. Si une vente coûte plus que cela en publicité, tu perds de l’argent à chaque commande.'),
  ('D’où viennent les taux affichés ?','Ce sont des exemples. Les cotisations et les frais de paiement dépendent de ta situation : vérifie-les avant de décider.')]),
('abos','calculer-abonnements','Calculer le coût de ses abonnements par an','Liste tes abonnements et vois leur coût par mois, par an et sur cinq ans, du plus cher au moins cher.',
 [('Pourquoi regarder le coût par an ?','Un abonnement à 12 € par mois paraît léger. Il représente 144 € par an.'),
  ('Par où commencer ?','Relève tes abonnements sur les trois derniers relevés bancaires, sans oublier ceux payés une fois par an.')]),
('depenses','partager-depenses-groupe','Partager les dépenses d’un groupe','Indique qui a payé quoi : l’outil calcule la part de chacun et qui doit rembourser qui.',
 [('Comment est fait le calcul ?','Le total est divisé en parts égales. Ceux qui ont payé moins remboursent ceux qui ont payé plus, avec peu de virements.'),
  ('Et si quelqu’un n’a rien payé ?','Ajoute quand même son prénom avec 0, sinon il ne compte pas dans le partage.')]),
('trip','budget-voyage-moto','Calculer le budget d’un voyage à moto','Distance, essence, nuits, repas et ferry : estime le budget par personne, les jours de route et le nombre de pleins.',
 [('Quelle distance prévoir par jour ?','Sur petites routes, une journée est plus longue que sur autoroute pour la même distance. Baisse le nombre de kilomètres par jour si tu veux t’arrêter souvent.'),
  ('Comment est calculée l’autonomie ?','L’outil garde 15 % du réservoir en réserve. En zone isolée, prévois plus large.')]),
('emploi','comparer-deux-emplois','Comparer deux offres d’emploi','Compare deux salaires en tenant compte des heures, des trajets et des frais : découvre la vraie paie par heure.',
 [('Pourquoi compter les trajets ?','Une heure de route par jour, cinq jours par semaine, représente plus de vingt heures par mois. Un salaire plus élevé peut donc payer moins chaque heure prise.'),
  ('Ce que le calcul ne dit pas','Regarde aussi les primes, la mutuelle, l’ambiance, le télétravail et l’évolution possible.')]),
('lieux','checklist-etat-des-lieux','Préparer un état des lieux pièce par pièce','Crée une liste de contrôle pour un état des lieux d’entrée ou de sortie : compteurs, clés, murs, équipements et photos.',
 [('Comment décrire un défaut ?','Sois précis : « rayure de 10 cm à gauche de la fenêtre » est plus utile que « mur usé ». Prends une photo datée.'),
  ('Est-ce un document officiel ?','Non, c’est une liste pour ne rien oublier. L’état des lieux signé par les deux parties reste le document qui compte.')]),
]
def head(t,d,url):
    return f'''<!DOCTYPE html>
<html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(t)}</title><meta name="description" content="{e(d)}"><link rel="canonical" href="{BASE}{url}">
<meta property="og:title" content="{e(t)}"><meta property="og:description" content="{e(d)}">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Crect width='32' height='32' rx='7' fill='%23c8202f'/%3E%3Cpath d='M8 17l5 5 11-12' fill='none' stroke='white' stroke-width='4'/%3E%3C/svg%3E">
<link rel="stylesheet" href="style.css"></head><body>
'''
foot='<footer class="wrap"><a href="./">Tous les outils</a> · <a href="mentions.html">Mentions et vie privée</a></footer>'
for i,s,t,d,qs in P:
    links=''.join(f'<li><a href="{x[1]}.html">{e(x[2])}</a></li>' for x in P if x[0]!=i)
    (R/f'{s}.html').write_text(head(t,d,s+'.html')+f'''<div class="wrap"><header><a class="home" href="./">Petits outils</a><h1>{e(t)}</h1><p>{e(d)}</p></header>
<main data-tool="{i}"><div class="cols"><form id="form"></form><div id="out" aria-live="polite"></div></div>
<div class="acts"><button id="copy" type="button">Copier le résultat</button><button id="clear" type="button">Vider</button><button id="ex" type="button">Remettre l’exemple</button></div>
<p class="note">Les valeurs de départ sont des exemples. Tes saisies restent dans ton navigateur.</p>
<noscript><p>Cet outil a besoin de JavaScript.</p></noscript></main>
<section>{''.join(f'<h2>{e(q)}</h2><p>{e(a)}</p>' for q,a in qs)}</section>
<nav><h2>Autres outils gratuits</h2><ul>{links}</ul></nav></div>{foot}
<script src="app.js"></script></body></html>
''')
T='Petits outils gratuits pour acheter, vendre et compter';D='Dix petits outils gratuits en français : vérifier une annonce, calculer une marge, partager des dépenses, comparer deux emplois. Sans inscription.'
(R/'index.html').write_text(head(T,D,'')+f'''<div class="wrap"><header><h1>{T}</h1><p>Dix outils simples, sans inscription. Choisis, remplis, lis le résultat.</p></header>
<ul class="list">{''.join(f'<li><a href="{s}.html"><b>{e(t)}</b><span>{e(d)}</span></a></li>' for _,s,t,d,_ in P)}</ul></div>{foot}</body></html>
''')
(R/'mentions.html').write_text(head('Mentions et vie privée – Petits outils','Éditeur, hébergeur et données du site Petits outils.','mentions.html')+f'''<div class="wrap"><header><a class="home" href="./">Petits outils</a><h1>Mentions et vie privée</h1></header><main>
<h2>Éditeur</h2><p>Site personnel, gratuit et sans vente. Contact : <a href="https://github.com/petits-outils-fr/petit-outils/issues">page de contact sur GitHub</a>. N’y écris rien de confidentiel, elle est publique.</p>
<h2>Hébergeur</h2><p>GitHub, Inc., 88 Colin P. Kelly Jr. Street, San Francisco, CA 94107, États-Unis. GitHub peut enregistrer l’adresse IP des visiteurs pour la sécurité.</p>
<h2>Tes données</h2><p>Ce que tu écris dans les outils reste dans ton navigateur et n’est envoyé nulle part. Le site ne dépose pas de cookie.</p>
<h2>Limites</h2><p>Les résultats sont des aides au calcul. Ils ne remplacent pas l’avis d’un professionnel.</p></main></div>{foot}</body></html>
''')
urls=['']+[p[1]+'.html' for p in P]
(R/'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+''.join(f'<url><loc>{BASE}{u}</loc></url>' for u in urls)+'</urlset>\n')
(R/'.nojekyll').write_text('')
