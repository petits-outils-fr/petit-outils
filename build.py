"""Construit les pages du site. Lancer : python3 build.py"""
import html, json, pathlib
BASE='https://petits-outils-fr.github.io/'
R=pathlib.Path(__file__).parent; e=html.escape
P=[
('conges','ponts-2027-quels-jours-poser','Ponts 2027 : quels jours poser ?','Indique tes jours de congé : l’outil trouve les dates à poser pour avoir le plus de repos en 2027.',
 [('Quels sont les jours fériés utiles en 2027 ?','Sept jours fériés sur onze tombent du lundi au vendredi. L’Ascension, le 6 mai, et l’Armistice, le 11 novembre, tombent un jeudi : un seul jour posé donne quatre jours de repos.'),
  ('Comment l’outil choisit-il ?','Il compare toutes les périodes possibles de l’année et garde la combinaison qui donne le plus de jours de repos, sans dépasser ton solde. « Plusieurs ponts » cherche des pauses d’au moins 4 jours, « Longues vacances » d’au moins 9 jours.'),
  ('À vérifier avec ton employeur','Les dates restent soumises à son accord. Les règles changent aussi si tu travailles le samedi ou en équipe.')]),
('travail','prix-en-heures-de-travail','Combien d’heures de travail coûte cet achat ?','Transforme un prix en heures et en journées de travail avant de sortir ta carte.',
 [('Pourquoi raisonner en heures ?','Un prix en euros reste abstrait. Le même prix en journées de travail aide à savoir si l’achat vaut l’effort.'),
  ('Quel salaire indiquer ?','Ton salaire net, celui qui arrive sur ton compte. Tu peux aussi enlever tes charges fixes pour un résultat plus sévère.')]),
('direct','salaire-en-direct','Combien gagnes-tu en ce moment ? Le compteur en direct','Regarde ton salaire avancer seconde après seconde pendant ta journée de travail.',
 [('Comment est fait le calcul ?','Ton salaire mensuel est réparti sur tes heures de travail, puis sur la journée en cours, du début à la fin.'),
  ('Le compteur s’arrête-t-il ?','Oui, à l’heure de fin que tu as choisie. Il repart le lendemain.')]),
('jours','age-en-jours','Quel est ton âge en jours ?','Découvre ton âge en jours et la date de ton prochain cap : 10 000, 15 000 ou 20 000 jours.',
 [('À quel âge a-t-on 10 000 jours ?','Un peu après 27 ans et 4 mois. C’est une occasion originale de fêter quelqu’un.'),
  ('Une idée de cadeau','Calcule le cap d’un proche, note la date et envoie-lui le résultat le jour même.')]),
('defi','defi-epargne-52-semaines','Défi épargne : atteindre ton objectif en 52 semaines','Choisis un objectif et un rythme : l’outil donne le montant à mettre de côté chaque semaine.',
 [('Quel rythme choisir ?','Progressif : on commence petit et on augmente. Inversé : le plus dur est fait au début. Régulier : toujours le même montant.'),
  ('Et si je rate une semaine ?','Répartis le montant manquant sur les semaines suivantes. Mieux vaut continuer avec moins que d’arrêter.')]),
('rebours','compte-a-rebours','Compte à rebours avant un événement','Mariage, voyage ou anniversaire : combien de jours restent-ils ? Partage le compte à rebours avec tes proches.',
 [('Le lien reste-t-il à jour ?','Oui. Le nombre de jours est recalculé à chaque ouverture du lien.'),
  ('Que veut dire J-10 ?','Il reste dix jours avant l’événement. Le jour J est celui de l’événement.')]),
('equipes','tirage-equipes','Tirage au sort d’équipes','Entre les prénoms, choisis le nombre d’équipes et lance le tirage. Le lien partagé montre le même résultat à tous.',
 [('Le tirage est-il équitable ?','Les prénoms sont mélangés au hasard, puis répartis à tour de rôle. Les équipes ont donc la même taille, à une personne près.'),
  ('Tout le monde voit-il le même résultat ?','Oui, si tu utilises le bouton de partage. Un nouveau tirage crée un nouveau lien.')]),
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
R1,R2,W,K,Y,G,B='#d0263a','#96152a','#ffffff','#2a1013','#ffb300','#1f8a70','#3f7fd0'
def ic(x): return f'<svg viewBox="0 0 64 64" aria-hidden="true">{x}</svg>'
I={
'conges':ic(f'<circle cx="46" cy="16" r="11" fill="{Y}" stroke="{K}" stroke-width="3"/><path d="M3 50q14-9 29 0t29 0v10H3z" fill="{B}"/><path d="M22 50q-1-18 6-30" stroke="{K}" stroke-width="4" fill="none"/><path d="M28 20q-12-8-21 3 11-4 21-3zM28 20q-11 1-13 14 6-10 13-14zM28 20q12-7 19 5-10-5-19-5zM28 20q9 3 8 15-3-9-8-15z" fill="{G}"/>'),
'travail':ic(f'<circle cx="27" cy="34" r="22" fill="{W}" stroke="{K}" stroke-width="4"/><path d="M27 20v14l9 6" fill="none" stroke="{R1}" stroke-width="5" stroke-linecap="round"/><circle cx="50" cy="48" r="12" fill="{Y}" stroke="{K}" stroke-width="3"/><path d="M54 43a6 6 0 1 0 0 10M43 47h8M43 51h7" fill="none" stroke="{K}" stroke-width="2.500"/>'),
'direct':ic(f'<path d="M10 24h44v24q0 9-9 9H19q-9 0-9-9z" fill="{G}"/><path d="M10 24h44v8H10z" fill="#166b57"/><circle cx="32" cy="15" r="11" fill="{Y}" stroke="{K}" stroke-width="3"/><path d="M36 11a5 5 0 1 0 0 8M26 14h8M26 17h7" fill="none" stroke="{K}" stroke-width="2.200"/><path d="M20 46l8-8 6 5 11-9" fill="none" stroke="{W}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>'),
'jours':ic(f'<path d="M8 36h48v20H8z" fill="{R1}"/><path d="M8 36h48v7q-6 7-12 0-6 7-12 0-6 7-12 0-6 7-12 0z" fill="{W}"/><path d="M20 36V22M32 36V22M44 36V22" stroke="{B}" stroke-width="5"/><path d="M20 20q-5-5 0-11 5 6 0 11zM32 20q-5-5 0-11 5 6 0 11zM44 20q-5-5 0-11 5 6 0 11z" fill="{Y}" stroke="{K}" stroke-width="2"/>'),
'defi':ic(f'<path d="M10 34q0-17 22-17 7 0 12 3l9-5v11q3 3 4 7h4v11h-5q-3 5-8 7v7H38v-5H27v5H17v-8q-7-5-7-16z" fill="#ff8fa0" stroke="{K}" stroke-width="3" stroke-linejoin="round"/><circle cx="46" cy="31" r="2.500" fill="{K}"/><path d="M24 25q7-3 14 0" stroke="{K}" stroke-width="3" fill="none"/><circle cx="30" cy="9" r="6" fill="{Y}" stroke="{K}" stroke-width="3"/>'),
'rebours':ic(f'<path d="M14 7h36M14 57h36" stroke="{K}" stroke-width="6" stroke-linecap="round"/><path d="M18 9h28q0 14-11 23 11 9 11 23H18q0-14 11-23-11-9-11-23z" fill="{W}" stroke="{K}" stroke-width="3"/><path d="M23 19h18q-3 6-9 11-6-5-9-11zM21 54q2-9 11-13 9 4 11 13z" fill="{R1}"/>'),
'equipes':ic(f'<rect x="6" y="20" width="34" height="34" rx="7" transform="rotate(-10 23 37)" fill="{R1}"/><g fill="{W}"><circle cx="15" cy="30" r="3.500"/><circle cx="23" cy="37" r="3.500"/><circle cx="31" cy="44" r="3.500"/></g><rect x="34" y="8" width="24" height="24" rx="5" transform="rotate(14 46 20)" fill="{B}"/><g fill="{W}"><circle cx="42" cy="15" r="3"/><circle cx="50" cy="25" r="3"/></g>'),
'annonce':ic(f'<rect x="8" y="6" width="36" height="46" rx="5" fill="{W}" stroke="{K}" stroke-width="3"/><rect x="14" y="13" width="24" height="13" rx="2" fill="{Y}"/><path d="M14 33h20M14 40h12" stroke="{K}" stroke-width="3"/><circle cx="41" cy="40" r="11" fill="#cfe6ff" stroke="{R1}" stroke-width="5"/><path d="M49 48l9 10" stroke="{R2}" stroke-width="7" stroke-linecap="round"/>'),
'cout':ic(f'<path d="M6 40l6-14q2-5 8-5h22q5 0 8 5l7 9q3 2 3 6v5H6z" fill="{R1}"/><path d="M17 34l4-8h10v8zM35 26h8l6 8H35z" fill="#cfe6ff"/><circle cx="19" cy="46" r="7" fill="{K}"/><circle cx="46" cy="46" r="7" fill="{K}"/><circle cx="19" cy="46" r="3" fill="{W}"/><circle cx="46" cy="46" r="3" fill="{W}"/>'),
'plancher':ic(f'<path d="M7 9h25l26 26-22 22L7 32z" fill="{G}" stroke="{K}" stroke-width="3" stroke-linejoin="round"/><circle cx="18" cy="20" r="4.500" fill="{W}"/><path d="M29 32l10 10M35 27l10 10" stroke="{W}" stroke-width="4" stroke-linecap="round"/>'),
'vendre':ic(f'<rect x="8" y="10" width="38" height="46" rx="5" fill="{W}" stroke="{K}" stroke-width="3"/><path d="M16 22h22M16 31h16M16 40h10" stroke="{K}" stroke-width="3"/><path d="M30 46l3-10 19-22 8 7-19 22z" fill="{Y}" stroke="{K}" stroke-width="3" stroke-linejoin="round"/>'),
'marge':ic(f'<rect x="8" y="36" width="12" height="20" fill="{B}"/><rect x="26" y="24" width="12" height="32" fill="{G}"/><rect x="44" y="10" width="12" height="46" fill="{R1}"/><path d="M5 57h54" stroke="{K}" stroke-width="4" stroke-linecap="round"/>'),
'abos':ic(f'<rect x="7" y="11" width="50" height="46" rx="6" fill="{W}" stroke="{K}" stroke-width="3"/><path d="M7 17q0-6 6-6h38q6 0 6 6v8H7z" fill="{R1}"/><path d="M20 6v10M44 6v10" stroke="{K}" stroke-width="4" stroke-linecap="round"/><path d="M22 41a10 10 0 0 1 18-5M42 41a10 10 0 0 1-18 5" fill="none" stroke="{G}" stroke-width="4"/><path d="M41 29v8h-8M23 53v-8h8" fill="none" stroke="{G}" stroke-width="4"/>'),
'depenses':ic(f'<circle cx="32" cy="33" r="25" fill="{Y}" stroke="{K}" stroke-width="3"/><path d="M32 33V8a25 25 0 0 1 22 37z" fill="{R1}" stroke="{K}" stroke-width="3" stroke-linejoin="round"/><path d="M32 33l22 12a25 25 0 0 1-44 0z" fill="{B}" stroke="{K}" stroke-width="3" stroke-linejoin="round"/>'),
'trip':ic(f'<circle cx="14" cy="45" r="10" fill="none" stroke="{K}" stroke-width="5"/><circle cx="50" cy="45" r="10" fill="none" stroke="{K}" stroke-width="5"/><path d="M14 45l10-14h16l-8 14z" fill="{R1}"/><path d="M12 26h12l6 6h12l-4-14h7" fill="none" stroke="{K}" stroke-width="4" stroke-linejoin="round" stroke-linecap="round"/><path d="M40 20l10 25" stroke="{K}" stroke-width="4"/><path d="M8 25h16l5 7H14z" fill="{R2}"/>'),
'emploi':ic(f'<path d="M32 10v44M20 56h24" stroke="{K}" stroke-width="4" stroke-linecap="round"/><path d="M10 20l44-6" stroke="{K}" stroke-width="4" stroke-linecap="round"/><path d="M2 38l9-18 9 18zM44 32l9-18 9 18z" fill="none" stroke="{K}" stroke-width="2"/><path d="M1 38h20a10 9 0 0 1-20 0z" fill="{R1}"/><path d="M43 32h20a10 9 0 0 1-20 0z" fill="{G}"/>'),
'lieux':ic(f'<path d="M8 30L32 9l24 21v27H8z" fill="{W}" stroke="{K}" stroke-width="3" stroke-linejoin="round"/><path d="M3 32L32 6l29 26" fill="none" stroke="{R1}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/><path d="M20 41l8 8 16-17" fill="none" stroke="{G}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>'),
}
LOGO=f'<svg viewBox="0 0 40 40" aria-hidden="true"><path d="M13 12V8q0-3 3-3h8q3 0 3 3v4" fill="none" stroke="{K}" stroke-width="4"/><rect x="3" y="11" width="34" height="24" rx="5" fill="{R1}"/><rect x="3" y="20" width="34" height="4" fill="{R2}"/><rect x="16" y="17" width="8" height="10" rx="2" fill="{W}"/></svg>'
HERO=f"""<svg viewBox="0 0 560 470" role="img" aria-label="Une boîte à outils rouge ouverte, d’où sortent une annonce sous une loupe, une calculatrice, une clé et une étiquette de prix">
<ellipse cx="285" cy="440" rx="235" ry="20" fill="#d99f10"/>
<g transform="rotate(-10 150 190)"><rect x="78" y="70" width="150" height="220" rx="12" fill="{W}"/><rect x="94" y="88" width="118" height="78" rx="6" fill="#bfe0ff"/><path d="M94 166v-18l30-22 26 18 24-28 38 32v18z" fill="{G}"/><g fill="none" stroke="{K}" stroke-width="7"><circle cx="130" cy="150" r="11"/><circle cx="178" cy="150" r="11"/><path d="M130 150l14-20h22l12 20M160 122h12"/></g><path d="M94 186h96M94 206h112M94 226h70" stroke="#c9b3b6" stroke-width="9" stroke-linecap="round"/></g>
<g transform="rotate(8 410 200)"><rect x="352" y="96" width="122" height="210" rx="14" fill="{K}"/><rect x="368" y="114" width="90" height="40" rx="5" fill="#c9efdf"/><text x="449" y="144" text-anchor="end" font-family="monospace" font-size="27" font-weight="700" fill="{K}">78 €</text>{''.join(f'<rect x="{368+c*32}" y="{170+r*32}" width="25" height="24" rx="5" fill="{Y if c==2 else W}"/>' for r in range(3) for c in range(3))}</g>
<path d="M284 330V150" stroke="#8795a5" stroke-width="26"/><path d="M296 330V150" stroke="#6d7b8b" stroke-width="7"/><path d="M247 62q-20 22-12 52 8 28 36 40h32q26-12 34-40 8-30-14-52l-4 46-32 16-32-16z" fill="#8795a5"/><path d="M337 112q8-28-14-50l-4 46-32 16v30h16q26-12 34-42z" fill="#6d7b8b"/>
<circle cx="205" cy="236" r="46" fill="#e8f5ff" fill-opacity=".72" stroke="{R2}" stroke-width="15"/><path d="M181 218q8-14 24-16" stroke="{W}" stroke-width="8" stroke-linecap="round" fill="none"/><path d="M237 270l40 46" stroke="{R2}" stroke-width="20" stroke-linecap="round"/>
<path d="M196 300v-16q0-14 14-14h150q14 0 14 14v16" fill="none" stroke="{K}" stroke-width="0"/>
<path d="M62 296h446l-18 132q-2 14-16 14H96q-14 0-16-14z" fill="{R1}"/><path d="M285 296h223l-18 132q-2 14-16 14H285z" fill="#b91d31"/>
<rect x="46" y="284" width="478" height="34" rx="10" fill="{R2}"/><rect x="46" y="284" width="478" height="9" rx="4" fill="#e4586a"/>
<rect x="250" y="300" width="70" height="54" rx="9" fill="{W}"/><rect x="250" y="336" width="70" height="18" rx="8" fill="#e3d5d7"/><path d="M269 326l11 11 21-22" fill="none" stroke="{G}" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/>
<g transform="rotate(14 452 352)"><path d="M420 318l22-20 50 0q8 0 8 8v74q0 8-8 8h-64q-8 0-8-8z" fill="{Y}"/><circle cx="446" cy="318" r="7" fill="{R2}"/><text x="460" y="364" text-anchor="middle" font-family="sans-serif" font-size="30" font-weight="800" fill="{K}">40€</text></g>
</svg>"""
CATS=[('partager','À partager entre amis',['conges','direct','jours','travail','rebours','equipes']),('acheter','Avant d’acheter',['annonce','cout']),('vendre','Pour vendre',['vendre','plancher','marge']),('compter','Pour compter',['depenses','defi','abos','emploi']),('partir','Pour partir ou déménager',['trip','lieux'])]
BY={p[0]:p for p in P}
def head(t,d,url,ld=''):
    return f"""<!DOCTYPE html>
<html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(t)}</title><meta name="description" content="{e(d)}"><link rel="canonical" href="{BASE}{url}">
<meta property="og:type" content="website"><meta property="og:locale" content="fr_FR"><meta property="og:site_name" content="Petits outils"><meta property="og:url" content="{BASE}{url}">
<meta property="og:title" content="{e(t)}"><meta property="og:description" content="{e(d)}"><meta property="og:image" content="{BASE}partage.png"><meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#ffd23f"><link rel="icon" href="icone.svg" type="image/svg+xml"><link rel="stylesheet" href="style.css">{ld}</head><body>
<header class="wrap top"><a class="logo" href="./">{LOGO}Petits outils</a><nav aria-label="Rubriques">{''.join(f'<a href="./#{c}">{n}</a>' for c,n in (('partager','À partager'),('acheter','Acheter'),('vendre','Vendre'),('compter','Compter'),('partir','Partir')))}</nav></header>
"""
foot='<footer class="wrap"><a href="./">Tous les outils</a><a href="mentions.html">Mentions et vie privée</a></footer>'
def card(p): return f'<li><a href="{p[1]}.html">{I[p[0]]}<span style="margin:0;color:inherit"><b>{e(p[2])}</b><span>{e(p[3])}</span></span></a></li>'
def ld(o): return '<script type="application/ld+json">'+json.dumps(o,ensure_ascii=False).replace('<','\\u003c')+'</script>'
for i,s,t,d,qs in P:
    cat=next(c for c in CATS if i in c[2]); rel=[x for x in cat[2] if x!=i]; rel+=[x for x in ('conges','travail','depenses') if x!=i and x not in rel]
    j=ld({'@context':'https://schema.org','@type':'WebApplication','name':t,'description':d,'url':BASE+s+'.html','inLanguage':'fr','applicationCategory':'UtilitiesApplication','operatingSystem':'Tous','offers':{'@type':'Offer','price':'0','priceCurrency':'EUR'}})
    (R/f'{s}.html').write_text(head(t,d,s+'.html',j)+f"""<main class="wrap"><div class="page"><div><h1>{e(t)}</h1><p>{e(d)}</p></div>{I[i]}</div>
<div class="tool" data-tool="{i}"><div class="cols"><form id="form"></form><div id="out" aria-live="polite"></div></div>
<div class="acts"><button class="btn" id="share" type="button">Partager ce résultat</button><button class="btn two" id="copy" type="button">Copier le texte</button><button class="btn two" id="clear" type="button">Vider</button><button class="btn two" id="ex" type="button">Remettre l’exemple</button></div>
<p class="note">Les valeurs de départ sont des exemples. Rien n’est envoyé : tes saisies restent dans ton navigateur. Si tu partages un résultat, le lien contient ce que tu as écrit.</p>
<noscript><p>Cet outil a besoin de JavaScript.</p></noscript></div></main>
<div class="band"><div class="wrap"><div class="text">{''.join(f'<section><h2>{e(q)}</h2><p>{e(a)}</p></section>' for q,a in qs)}</div>
<div class="more"><h2>Continuer avec</h2><ul class="list">{''.join(card(BY[x]) for x in rel[:3])}</ul></div></div></div>{foot}
<script src="app.js"></script></body></html>
""")
T='Petits outils gratuits pour acheter, vendre et compter';D='Outils gratuits en français : ponts 2027, salaire en direct, âge en jours, dépenses entre amis, annonces d’occasion. Sans inscription.'
FAQ=[('Est-ce vraiment gratuit ?','Oui. Tous les outils sont gratuits et sans inscription.'),('Que deviennent mes informations ?','Elles restent dans ton navigateur. Le site ne les reçoit pas. Seule exception : si tu partages un résultat, le lien contient tes saisies.'),('Puis-je faire confiance aux résultats ?','Les calculs sont simples et dépendent de ce que tu saisis. Pour une décision importante, vérifie les montants et demande l’avis d’un professionnel.'),('Ça marche sur téléphone ?','Oui, dans le navigateur, sans rien installer.')]
(R/'index.html').write_text(head(T,D,'',ld({'@context':'https://schema.org','@type':'WebSite','name':'Petits outils','url':BASE,'inLanguage':'fr'}))+f"""<main><div class="wrap hero"><div><h1>Le bon calcul avant d’acheter, de vendre ou de partir</h1><p>{len(P)} outils gratuits qui donnent une réponse claire en une minute.</p><a class="btn" href="ponts-2027-quels-jours-poser.html">Mes ponts 2027</a><a class="btn two" href="#outils">Voir les outils</a></div>{HERO}</div>
<div class="band" id="outils"><div class="wrap"><div class="find"><h2>De quoi as-tu besoin ?</h2><label for="q">Chercher un outil<input id="q" type="search" placeholder="moto, prix, voyage…" autocomplete="off"></label></div><p id="none" hidden>Aucun outil ne correspond. Essaie un mot plus court.</p>
{''.join(f'<section class="cat" id="{c}"><h3>{e(n)}</h3><ul class="list">{"".join(card(BY[x]) for x in l)}</ul></section>' for c,n,l in CATS)}</div></div>
<div class="wrap" style="padding-block:clamp(34px,5vw,60px)"><h2>Simple, du début à la fin</h2><ul class="steps"><li><b>Choisis</b>Un outil pour une question. Pas de menu compliqué.</li><li><b>Remplis</b>Un exemple est déjà affiché. Remplace-le par tes chiffres.</li><li><b>Partage</b>Envoie le résultat à tes amis ou au vendeur, avec un simple lien.</li></ul></div>
<div class="band"><div class="wrap faq"><h2>Questions fréquentes</h2><div>{''.join(f'<details{" open" if k==0 else ""}><summary>{e(q)}</summary><p>{e(a)}</p></details>' for k,(q,a) in enumerate(FAQ))}</div></div></div></main>{foot}
<script>{{const q=document.getElementById('q'),n=s=>s.toLowerCase().normalize('NFD').replace(/[\\u0300-\\u036f]/g,'');q.oninput=()=>{{const v=n(q.value.trim());let any=false;for(const c of document.querySelectorAll('.cat')){{let s=false;for(const l of c.querySelectorAll('li')){{l.hidden=!n(l.textContent).includes(v);s=s||!l.hidden}}c.hidden=!s;any=any||s}}document.getElementById('none').hidden=any}}}}</script></body></html>
""")
(R/'mentions.html').write_text(head('Mentions et vie privée – Petits outils','Éditeur, hébergeur et données du site Petits outils.','mentions.html')+f"""<main class="band"><div class="wrap doc"><h1 style="margin-bottom:26px">Mentions et vie privée</h1>
<h2>Éditeur</h2><p>Site personnel, gratuit et sans vente. Contact : <a href="https://github.com/petits-outils-fr/petits-outils-fr.github.io/issues">page de contact sur GitHub</a>. N’y écris rien de confidentiel, elle est publique.</p>
<h2>Hébergeur</h2><p>GitHub, Inc., 88 Colin P. Kelly Jr. Street, San Francisco, CA 94107, États-Unis. GitHub peut enregistrer l’adresse IP des visiteurs pour la sécurité.</p>
<h2>Tes données</h2><p>Ce que tu écris reste dans ton navigateur. Si tu partages un résultat, le lien contient tes saisies et toute personne qui le reçoit peut les lire. Le site ne dépose pas de cookie.</p>
<h2>Limites</h2><p>Les résultats sont des aides au calcul. Ils ne remplacent pas l’avis d’un professionnel.</p></div></main>{foot}</body></html>
""")
(R/'404.html').write_text(head('Page introuvable – Petits outils','Cette page n’existe pas.','404.html').replace('href="./','href="/').replace('href="style.css"','href="/style.css"').replace('href="icone.svg"','href="/icone.svg"').replace('<link rel="canonical"','<meta name="robots" content="noindex"><link rel="canonical"')+'<main class="wrap" style="padding-block:60px"><h1>Cette page n’existe pas</h1><p style="margin:16px 0 24px">L’adresse a peut-être changé.</p><a class="btn" href="/">Voir les outils</a></main></body></html>\n')
(R/'icone.svg').write_text(LOGO.replace('<svg ','<svg xmlns="http://www.w3.org/2000/svg" '))
urls=['']+[p[1]+'.html' for p in P]
(R/'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+''.join(f'<url><loc>{BASE}{u}</loc></url>' for u in urls)+'</urlset>\n')
(R/'robots.txt').write_text(f'User-agent: *\nAllow: /\nSitemap: {BASE}sitemap.xml\n')
(R/'.nojekyll').write_text('')
(R/'partage-source.html').write_text(f'<!DOCTYPE html><meta charset="utf-8"><link rel="stylesheet" href="style.css"><style>:root{{color-scheme:light}}body{{width:1200px;height:630px;display:grid;grid-template-columns:600px 520px;align-items:center;gap:20px;padding:0 30px 0 50px}}h1{{font-size:62px}}</style><div><p style="font-weight:800;font-size:30px;margin-bottom:18px">Petits outils</p><h1>Le bon calcul avant d’acheter, de vendre ou de partir</h1></div>{HERO}')
