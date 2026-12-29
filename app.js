{
const $=i=>document.getElementById(i),esc=s=>String(s).replace(/[&<>"']/g,c=>'&#'+c.charCodeAt(0)+';');
const n=x=>{const v=parseFloat(String(x??'').replace(/\s/g,'').replace(',','.'));return isFinite(v)?v:0};
const eu=(x,d=2)=>isFinite(x)?x.toLocaleString('fr-FR',{minimumFractionDigits:d,maximumFractionDigits:d})+' €':'–';
const li=a=>'<ul>'+a.map(x=>'<li>'+esc(x)+'</li>').join('')+'</ul>',row=(a,b)=>`<div class="row"><span>${esc(a)}</span><b>${esc(b)}</b></div>`;
const big=(t,c='')=>`<p class="big ${c}">${esc(t)}</p>`,sec=(t,a)=>a.length?`<h3>${esc(t)}</h3>`+li(a):'';
const lines=t=>String(t||'').split('\n').map(l=>l.split(';').map(x=>x.trim())).filter(l=>l[0]);
const year=new Date().getFullYear();

function annonce(v){
 const raw=v.txt||'',t=raw.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g,'').replace(/’/g,"'");
 if(!t.trim())return '<p>Colle le texte d’une annonce pour voir les points à vérifier.</p>';
 // on retire les formules rassurantes pour ne pas les compter comme des défauts
 const w=t.replace(/(sans|pas de|aucune) contre[- ]?visite/g,' '),u=t.replace(/(aucune?|pas de|pas d'|sans|ni|zero|jamais( eu)?( d'| de)?|non)\s*(voyant|bruit|fuite|rouille|corrosion|choc|chut|accident|panne|frais|fum)[a-z]*/g,' ');
 const moto=v.type==='Moto',age=Math.max(0,year-n(v.an)),km=n(v.km),A=[],M=[],E=[],Q=[];
 const has=r=>r.test(u);
 if(has(/acompte|arrhes|mandat|western union|transcash|\bpcs\b|coupon|virement avant/))A.push('Paiement demandé avant la visite : ne verse rien sans avoir vu le véhicule et ses papiers.');
 if(has(/en l'etat|pour pieces|dans l'etat/))A.push('« En l’état » : le vendeur annonce peut-être un défaut. Fais préciser lequel par écrit.');
 if(/(sans|pas de|pas d'|pas le) (ct|controle technique)|ct (a faire|a prevoir|refuse|perime)|contre[- ]visite|controle technique (a faire|a prevoir|refuse|perime)/.test(w))A.push('Contrôle technique absent, périmé ou défavorable : chiffre les réparations avant de discuter du prix.');
 if(has(/voyant|bruit|fuite|\bfume\b|surchauffe|claque|broute|rate au ralenti|consomme de l'huile/))A.push('Un symptôme mécanique est cité : demande un diagnostic ou un devis de garage.');
 if(has(/accident|\bchocs?\b|\bchut|\bvge\b|\bvei\b|epave/))A.push('Accident ou chute évoqué : demande les photos avant réparation et les factures.');
 if(has(/rouille|corrosion/))A.push('Corrosion évoquée : regarde les dessous et les points de fixation.');
 if(has(/compteur (remplace|change|hs)|kilometrage (non )?(garanti|reel inconnu)/))A.push('Doute sur le kilométrage : compare-le aux factures et aux contrôles techniques.');
 if(/pas a mon nom|carte grise (en cours|pas|non|perdue)|je vends pour/.test(t))A.push('La carte grise n’est peut-être pas au nom du vendeur : demande son identité et son lien avec le propriétaire.');
 if(has(/debride|(version|vendue?|en) full|reprogramm|stage 1|decata|ligne complete/))A.push('Modification possible : vérifie l’homologation et préviens ton assureur.');
 if(has(/urgent|depart a l'etranger|\bvite\b/))A.push('Vendeur pressé : ne te laisse pas presser pour autant.');
 if(km&&age>1){const a=km/age,[lo,hi]=moto?[1000,15000]:[4000,30000];
  if(a<lo)A.push(`Très peu roulé (environ ${Math.round(a).toLocaleString('fr-FR')} km par an) : demande les preuves et l’âge des pneus et des fluides.`);
  if(a>hi)A.push(`Usage intensif (environ ${Math.round(a).toLocaleString('fr-FR')} km par an) : demande quel type de trajets.`)}
 if(!/\bct\b|controle technique/.test(t))M.push('Le contrôle technique');if(!/facture/.test(t))M.push('Les factures');
 if(!/entretien|revision|vidange|carnet/.test(t))M.push('L’entretien');if(!/main\b|proprietaire/.test(t))M.push('Le nombre de propriétaires');
 if(!/pneu/.test(t))M.push('L’état des pneus');if(!km&&!/\d\s?km/.test(t))M.push('Le kilométrage');
 if(moto){if(km>=15000)E.push('Kit chaîne, sauf moto à cardan');if(km>=20000)E.push('Jeu aux soupapes, selon le carnet du modèle');if(km>=40000)E.push('Suspension, roulements et embrayage');if(age>=5)E.push('Pneus, durites et liquide de frein, à cause de l’âge')}
 else{if(km>=80000||age>=8)E.push('Courroie de distribution si le moteur en a une : date et facture');if(km>=60000)E.push('Disques et plaquettes de frein');if(km>=120000)E.push('Embrayage et amortisseurs');if(age>=5)E.push('Batterie, pneus et liquides')}
 Q.push('Pourquoi le vendez-vous, et depuis quand l’avez-vous ?','Puis-je voir la carte grise, le certificat de non-gage et les factures avant de me déplacer ?','Le moteur sera-t-il froid à mon arrivée ?');
 if(M.length)Q.push('Pouvez-vous préciser : '+M.map(x=>x.toLowerCase()).join(', ')+' ?');
 const ct=moto?5:4,leg=age>=ct?`À cet âge, la vente demande en principe un contrôle technique de moins de 6 mois. Vérifie la règle sur Service-Public.fr.`:'';
 const msg=`Bonjour, votre ${moto?'moto':'voiture'} m’intéresse. ${Q[1]} ${M.length?'Il me manque aussi : '+M.map(x=>x.toLowerCase()).join(', ')+'. ':''}${E.length?'Avez-vous une facture récente pour ce point : '+E[0].toLowerCase()+' ? ':''}Merci.`;
 return big(A.length?A.length+(A.length>1?' alertes':' alerte'):'Aucune alerte dans le texte',A.length?'bad':'ok')+sec('À éclaircir',A)+sec('L’annonce n’en parle pas',M)+sec('Dépenses à anticiper',E)+sec('Questions à poser',Q)+`<h3>Message prêt à envoyer</h3><pre>${esc(msg)}</pre><p class="note">${leg} Cet outil lit seulement le texte. Il ne garantit pas l’état du véhicule.</p>`}

function depenses(v){
 const p={};for(const [a,b] of lines(v.l))p[a]=(p[a]||0)+n(b);
 const k=Object.keys(p);if(k.length<2)return '<p>Ajoute au moins deux personnes, même avec 0.</p>';
 const tot=k.reduce((s,x)=>s+Math.round(p[x]*100),0),base=Math.floor(tot/k.length),rest=tot-base*k.length;
 const b=k.map((x,i)=>({x,s:Math.round(p[x]*100)-base-(i<rest?1:0)})),T=[];
 for(let g=0;g<200;g++){b.sort((a,c)=>a.s-c.s);const d=b[0],c=b.at(-1),m=Math.min(-d.s,c.s);if(m<=0)break;T.push([d.x,c.x,m]);d.s+=m;c.s-=m}
 return big(eu(tot/k.length/100))+'<p>par personne</p><h3>Qui rembourse qui</h3>'+(T.length?T.map(([a,c,m])=>row(a+' verse à '+c,eu(m/100))).join(''):'<p>Tout le monde est à égalité.</p>')+'<h3>Déjà payé</h3>'+k.map(x=>row(x,eu(p[x]))).join('')}

// ---- outils à partager ----
const day=86400000,iso=d=>`${d.getFullYear()}-${String(d.getMonth()+1).padStart(2,'0')}-${String(d.getDate()).padStart(2,'0')}`;
const pd=s=>{const m=/^(\d{4})-(\d\d)-(\d\d)$/.exec(s||'');if(!m)return null;const d=new Date(+m[1],m[2]-1,+m[3]);return d.getMonth()===m[2]-1?d:null};
const now=()=>{const d=new Date();return new Date(d.getFullYear(),d.getMonth(),d.getDate())},add=(d,k)=>new Date(d.getFullYear(),d.getMonth(),d.getDate()+k);
const gap=(a,b)=>Math.round((Date.UTC(b.getFullYear(),b.getMonth(),b.getDate())-Date.UTC(a.getFullYear(),a.getMonth(),a.getDate()))/day);
const fr=(d,o={weekday:'long',day:'numeric',month:'long'})=>d.toLocaleDateString('fr-FR',o).replace(/\b1 (?=[a-zéû])/,'1er '),lg={day:'numeric',month:'long',year:'numeric'},nb=x=>x.toLocaleString('fr-FR'),pl=(x,w)=>`${nb(x)} ${w}${x>1?'s':''}`;
const dur=h=>{let m=Math.round(h*60);const a=Math.floor(m/60);m%=60;return a?`${nb(a)} h${m?' '+String(m).padStart(2,'0'):''}`:`${m} min`};
function feries(y){const a=y%19,b=Math.floor(y/100),c=y%100,d=Math.floor(b/4),e=b%4,f=Math.floor((b+8)/25),g=Math.floor((b-f+1)/3),h=(19*a+b-d-g+15)%30,i=Math.floor(c/4),k=c%4,l=(32+2*e+2*i-h-k)%7,m=Math.floor((a+11*h+22*l)/451),q=h+l-7*m+114,P=new Date(y,Math.floor(q/31)-1,q%31+1);
 return new Set([[0,1],[4,1],[4,8],[6,14],[7,15],[10,1],[10,11],[11,25]].map(([m,d])=>iso(new Date(y,m,d))).concat([1,39,50].map(k=>iso(add(P,k)))))}
function conges(v){
 const y=+v.y,N=Math.min(60,Math.max(0,Math.floor(n(v.n)))),Z=v.m==='Longues vacances',M=Z?15:4,Q=Z?9:4,F=feries(y);if(!N)return '<p>Indique le nombre de jours à poser.</p>';
 const D=[];for(let d=new Date(y,0,1);d.getFullYear()===y;d=add(d,1))D.push(d);
 const off=D.map(d=>d.getDay()%6===0||F.has(iso(d))),L=D.length,t0=now(),W=D.map(()=>[]);
 for(let i=0;i<L;i++){if(i&&off[i-1]||D[i]<t0)continue;let c=0;for(let e=i;e<L;e++){if(!off[e])c++;if(c>M)break;if(c&&e-i+1>=Q&&(e===L-1||!off[e+1]))W[i].push([e,c])}}
 const f=Array.from({length:L+3},()=>new Array(N+1).fill(0)),B=Array.from({length:L+3},()=>new Array(N+1).fill(null));
 for(let i=L-1;i>=0;i--)for(let k=0;k<=N;k++){f[i][k]=f[i+1][k];for(const w of W[i])if(w[1]<=k){const x=w[0]-i+1-w[1]*.001+f[w[0]+2][k-w[1]];if(x>f[i][k]+1e-9){f[i][k]=x;B[i][k]=w}}}
 const R=[];let i=0,k=N;while(i<L){const w=B[i][k];if(w){R.push([i,w[0],w[1]]);k-=w[1];i=w[0]+2}else i++}
 if(!R.length)return '<p>Pas assez de jours pour ce choix. Ajoute des jours ou choisis « Plusieurs ponts ».</p>';
 const tot=R.reduce((s,x)=>s+x[1]-x[0]+1,0),used=N-k;R.sort((a,b)=>(b[1]-b[0]+1)/b[2]-(a[1]-a[0]+1)/a[2]);
 return big(pl(tot,'jour')+' de repos','ok')+`<p>avec ${pl(used,'jour')} posé${used>1?'s':''} en ${y}, week-ends et jours fériés compris</p><h3>Quand poser, du plus rentable au moins rentable</h3>`+R.map(([a,b,c])=>row(`Du ${fr(D[a],{day:'numeric',month:'long'})} au ${fr(D[b],{day:'numeric',month:'long'})} : poser ${D.slice(a,b+1).filter((d,q)=>!off[a+q]).map(d=>fr(d,{weekday:'short',day:'numeric'})).join(', ')}`,`${b-a+1} j pour ${c}`)).join('')+'<p class="note">Semaine du lundi au vendredi, jours fériés de métropole. Certaines entreprises font travailler le lundi de Pentecôte.</p>'}
function equipes(v){const P=lines(v.l).map(x=>x[0]),k=Math.max(2,Math.floor(n(v.k))||2);if(P.length<k)return '<p>Il faut au moins une personne par équipe.</p>';
 let s=Math.floor(n(v.s))||1;const rnd=()=>{s=s+0x6D2B79F5|0;let x=Math.imul(s^s>>>15,1|s);x=x+Math.imul(x^x>>>7,61|x)^x;return((x^x>>>14)>>>0)/4294967296};
 for(let i=P.length-1;i>0;i--){const q=Math.floor(rnd()*(i+1));[P[i],P[q]]=[P[q],P[i]]}
 return Array.from({length:k},(_,i)=>`<h3>Équipe ${i+1}</h3><p class="big" style="font-size:24px">${P.filter((_,q)=>q%k===i).map(esc).join(', ')}</p>`).join('')+`<h3>Et pour l’addition…</h3><p>C’est ${esc(P[Math.floor(rnd()*P.length)])} qui invite.</p>`}
const Y=new Date().getFullYear()+(new Date().getMonth()>10?1:0);

const T=[
{id:'conges',nm:'Ponts et congés',f:[['y','Année',[String(Y),String(Y+1)]],['n','Jours à poser'],['m','Je préfère',['Plusieurs ponts','Longues vacances'],]],x:{y:String(Y),n:10,m:'Plusieurs ponts'},r:conges},
{id:'travail',nm:'Prix en heures de travail',f:[['p','Prix de l’achat (€)'],['s','Salaire net par mois (€)'],['h','Heures par semaine'],['o','Objet']],x:{p:1200,s:1600,h:35,o:'Nouveau téléphone'},
 r:v=>{const H=n(v.h)*52/12,t=H?n(v.s)/H:0;if(!t)return '<p>Indique ton salaire et tes heures.</p>';const x=n(v.p)/t,j=x/(n(v.h)/5);return big(dur(x))+`<p>de travail pour : ${esc(v.o||'cet achat')}</p>`+row('En journées de travail',j.toLocaleString('fr-FR',{maximumFractionDigits:1}))+row('Tu gagnes par heure',eu(t))+row('Part de ton salaire du mois',Math.round(n(v.p)/n(v.s)*100)+' %')+'<p class="note">Avant d’acheter, demande-toi si l’objet vaut ce temps.</p>'}},
{id:'direct',nm:'Salaire en direct',live:1,f:[['s','Salaire net par mois (€)'],['h','Heures par semaine'],['d','Début de journée','H:'],['f','Fin de journée','H:']],x:{s:1600,h:35,d:'09:00',f:'17:00'},
 r:v=>{const m=t=>{const q=/^(\d\d):(\d\d)/.exec(t||'');return q?q[1]*60+ +q[2]:NaN},a=m(v.d),b=m(v.f),H=n(v.h)*52/12,t=H?n(v.s)/H:0,z=new Date(),c=z.getHours()*60+z.getMinutes()+z.getSeconds()/60;if(!t||!(b>a))return '<p>Indique ton salaire, puis une fin de journée après le début.</p>';
  const g=n(v.h)/5*t,k=Math.min(1,Math.max(0,(c-a)/(b-a)));return `<p>Gagné aujourd’hui</p>`+big(eu(g*k),'ok')+`<div style="height:14px;border-radius:7px;background:var(--panel);margin:14px 0;overflow:hidden"><div style="height:100%;width:${(k*100).toFixed(2)}%;background:var(--btn)"></div></div>`+row('Journée complète',eu(g))+row('Par minute',eu(t/60))+row('Une pause de 10 minutes',eu(t/6))+`<p class="note">${k<=0?'Ta journée n’a pas commencé.':k>=1?'Ta journée est finie.':'Le compteur avance tout seul.'} Il compte cinq jours égaux par semaine.</p>`}},
{id:'jours',nm:'Âge en jours',f:[['d','Date de naissance','D'],['p','Prénom']],x:{d:'2000-05-14',p:'Alex'},
 r:v=>{const d=pd(v.d),t=now();if(!d||d>t)return '<p>Indique une date de naissance passée.</p>';const a=gap(d,t),K=(Math.floor(a/1000)+1)*1000,G=(Math.floor(a/10000)+1)*10000,D=add(d,K),E=add(d,G);let h=new Date(t.getFullYear(),d.getMonth(),d.getDate());if(h<t)h=new Date(t.getFullYear()+1,d.getMonth(),d.getDate());
  return big(pl(a,'jour'))+`<p>${v.p?esc(v.p)+' a cet âge aujourd’hui':'C’est ton âge aujourd’hui'}</p><h3>À fêter</h3>`+row(`${nb(K)} jours`,fr(D,lg))+(G!==K?row(`${nb(G)} jours`,fr(E,lg)):'')+row('Prochain anniversaire',gap(t,h)?`dans ${pl(gap(t,h),'jour')}`:'aujourd’hui')+row('En semaines',nb(Math.floor(a/7)))+`<p class="note">Naissance : un ${esc(fr(d,{weekday:'long'}))}.</p>`}},
{id:'defi',nm:'Défi épargne',f:[['g','Objectif (€)'],['m','Rythme',['Progressif','Inversé','Régulier']],['w','Nombre de semaines','w']],x:{g:1000,m:'Progressif',w:52},
 r:v=>{const w=Math.min(520,Math.max(1,Math.floor(n(v.w)))),g=Math.round(n(v.g)*100);if(!g)return '<p>Indique un objectif.</p>';const S=w*(w+1)/2,c=i=>v.m==='Régulier'?Math.round(g*i/w):v.m==='Inversé'?Math.round(g*(S-(w-i)*(w-i+1)/2)/S):Math.round(g*i*(i+1)/2/S),a=i=>(c(i)-c(i-1))/100,s=[...new Set([1,2,3,4,Math.ceil(w/2),w-1,w])].filter(i=>i>0&&i<=w);
  return big(eu(a(1)))+'<p>à mettre de côté la première semaine</p><h3>Les étapes</h3>'+s.map(i=>row('Semaine '+i,`${eu(a(i))} → ${eu(c(i)/100)}`)).join('')+row('Date d’arrivée',fr(add(now(),w*7),lg))+'<p class="note">Le montant après la flèche est le total déjà épargné. Mets l’argent sur un compte séparé.</p>'}},
{id:'rebours',nm:'Compte à rebours',f:[['e','Événement','w'],['d','Date','D']],x:{e:'Week-end à la mer',d:iso(add(now(),120))},
 r:v=>{const d=pd(v.d);if(!d)return '<p>Choisis une date.</p>';const k=gap(now(),d);if(k<0)return big(`J+${nb(-k)}`)+`<p>${esc(v.e||'Événement')} : c’était le ${esc(fr(d,lg))}.</p>`;let w=0;for(let i=1;i<=Math.min(k,5000);i++)if(add(now(),i).getDay()%6)w++;return big(k?`J-${nb(k)}`:'C’est aujourd’hui !','ok')+`<p>${esc(v.e||'Événement')}</p>`+row('Date',fr(d,{...lg,weekday:'long'}))+row('En semaines',(k/7).toLocaleString('fr-FR',{maximumFractionDigits:1}))+row('Dodos restants',nb(k))+row('Jours du lundi au vendredi',nb(w))}},
{id:'equipes',nm:'Tirage d’équipes',btn:'Refaire le tirage',f:[['k','Nombre d’équipes','w'],['l','Participants, un par ligne','T'],['s','','X']],x:{k:2,l:'Alex\nSam\nLou\nNoé\nInès\nMax',s:7},r:equipes},
{id:'annonce',nm:'Vérifier une annonce',d:'Moto ou voiture d’occasion : les alertes, les oublis et les questions à poser.',f:[['type','Véhicule',['Moto','Voiture']],['an','Année'],['km','Kilométrage'],['txt','Texte de l’annonce','T']],
 x:{type:'Moto',an:year-8,km:42000,txt:'Trail 700 en bon état, aucune panne. Petite chute à l’arrêt côté droit. Quelques factures, pneus neufs. Vendue en l’état, CT à faire. Urgent, départ à l’étranger.'},r:annonce},
{id:'cout',nm:'Coût réel d’un véhicule',d:'Ce qu’il te coûte vraiment par mois, revente comprise.',f:[['a','Prix d’achat (€)'],['r','Revente estimée (€)'],['y','Années de garde'],['k','Km par an'],['c','Litres aux 100 km'],['p','Prix du litre (€)'],['s','Assurance par an (€)'],['e','Entretien par an (€)']],x:{a:7000,r:5000,y:3,k:8000,c:4.5,p:1.8,s:600,e:500},
 r:v=>{const y=n(v.y)||1,d=(n(v.a)-n(v.r))/y,f=n(v.k)*n(v.c)/100*n(v.p),t=d+f+n(v.s)+n(v.e);return big(eu(t/12,0))+'<p>par mois</p>'+row('Perte de valeur',eu(d/12,0))+row('Carburant',eu(f/12,0))+row('Assurance',eu(n(v.s)/12,0))+row('Entretien',eu(n(v.e)/12,0))+row('Coût par kilomètre',n(v.k)?eu(t/n(v.k)):'–')+row('Total sur la période',eu(t*y,0))}},
{id:'plancher',nm:'Prix de vente minimum',d:'Objet d’occasion : le prix sous lequel tu perds de l’argent.',f:[['a','Prix d’achat (€)'],['f','Remise en état (€)'],['p','Port et emballage (€)'],['c','Commission (%)'],['g','Bénéfice voulu (€)'],['o','Offre reçue (€)']],x:{a:40,f:8,p:6,c:5,g:20,o:70},
 r:v=>{const k=1-n(v.c)/100,c=n(v.a)+n(v.f)+n(v.p);if(k<=0)return '<p>La commission doit être inférieure à 100 %.</p>';const g=n(v.o)*k-c;return big(eu((c+n(v.g))/k))+'<p>prix à viser</p>'+row('Prix sans perte ni gain',eu(c/k))+(n(v.o)?row('Gain avec l’offre reçue',eu(g))+`<h3 class="${g>=n(v.g)?'ok':'bad'}">${g>=n(v.g)?'L’offre atteint ton objectif.':g>=0?'L’offre gagne moins que prévu.':'L’offre te fait perdre de l’argent.'}</h3>`:'')}},
{id:'vendre',nm:'Rédiger une annonce',d:'Un texte clair et honnête pour vendre un objet.',f:[['o','Objet'],['m','Marque et modèle'],['e','État',['Neuf','Très bon état','Bon état','État correct','À réparer']],['p','Prix (€)'],['a','Acheté en'],['v','Ville'],['d','Défauts','w'],['i','Accessoires inclus','w']],x:{o:'Casque moto',m:'Modèle intégral, taille M',e:'Très bon état',p:90,a:year-2,v:'Bordeaux',d:'une rayure légère à l’arrière',i:'housse et écran de rechange'},
 r:v=>`<h3>Titre</h3><pre>${esc([v.o,v.m].filter(Boolean).join(' – ')+(v.e?' – '+v.e.toLowerCase():''))}</pre><h3>Texte</h3><pre>${esc([`Je vends : ${v.o||'…'}${v.m?' ('+v.m+')':''}.`,v.e&&`État : ${v.e.toLowerCase()}.`,v.a&&`Acheté en ${v.a}.`,v.d?`À savoir : ${v.d}.`:'Aucun défaut signalé.',v.i&&`Inclus : ${v.i}.`,n(v.p)&&`Prix : ${eu(n(v.p),0)}.`,v.v&&`Remise en main propre à ${v.v}.`,'Je réponds aux questions et peux envoyer d’autres photos.'].filter(Boolean).join('\n'))}</pre>${sec('Photos à prendre',['Vue d’ensemble à la lumière du jour','Étiquette ou numéro du modèle','Chaque défaut en gros plan','Tous les accessoires ensemble'])}`},
{id:'marge',nm:'Marge d’un produit en ligne',d:'Ce qu’il reste après achat, frais, cotisations et publicité.',f:[['v','Prix de vente (€)'],['a','Achat et port (€)'],['f','Frais de paiement (%)'],['x','Frais fixes par vente (€)'],['c','Cotisations et impôt (%)'],['r','Provision retours (%)'],['p','Publicité par vente (€)'],['m','Frais fixes par mois (€)']],x:{v:159,a:75,f:2.1,x:0.3,c:13.4,r:5,p:25,m:53},
 r:v=>{const P=n(v.v),b=P-n(v.a)-P*(n(v.f)+n(v.c)+n(v.r))/100-n(v.x),g=b-n(v.p);return big(eu(g),g<0?'bad':'ok')+'<p>par vente</p>'+row('Part du prix de vente',P?(g/P*100).toFixed(0)+' %':'–')+row('Publicité à ne pas dépasser',eu(Math.max(0,b)))+row('Ventes par mois pour couvrir les frais',g>0?String(Math.ceil(n(v.m)/g)):'impossible')+'<p class="note">Les taux sont à vérifier pour ta situation.</p>'}},
{id:'abos',nm:'Compter ses abonnements',d:'Une ligne par abonnement : nom ; prix ; mois ou an.',f:[['l','Abonnements','T']],x:{l:'Vidéo ; 13,99 ; mois\nMusique ; 11,99 ; mois\nSalle de sport ; 29,90 ; mois\nStockage ; 30 ; an'},
 r:v=>{const a=lines(v.l).map(([x,p,u])=>[x,/^an/i.test(u||'')?n(p):n(p)*12]).sort((a,b)=>b[1]-a[1]),t=a.reduce((s,x)=>s+x[1],0);return big(eu(t,0))+'<p>par an</p>'+row('Par mois',eu(t/12))+row('Sur cinq ans',eu(t*5,0))+'<h3>Du plus cher au moins cher, par an</h3>'+a.map(x=>row(x[0],eu(x[1]))).join('')}},
{id:'depenses',nm:'Partager des dépenses',d:'Une ligne par dépense : prénom ; montant. Mets 0 pour ceux qui n’ont rien payé.',f:[['l','Dépenses','T']],x:{l:'Alex ; 180 ; logement\nSam ; 64,50 ; courses\nLou ; 0\nAlex ; 35 ; essence'},r:depenses},
{id:'trip',nm:'Budget d’un voyage à moto',d:'Jours de route, pleins et budget par personne.',f:[['k','Distance totale (km)'],['j','Km par jour'],['c','Litres aux 100 km'],['r','Réservoir (L)'],['p','Prix du litre (€)'],['n','Nuits'],['h','Nuit par personne (€)'],['m','Repas par jour (€)'],['f','Ferry et péages (€)'],['i','Imprévus (%)']],x:{k:2200,j:250,c:4.5,r:16,p:1.8,n:8,h:35,m:30,f:180,i:10},
 r:v=>{const L=n(v.k)*n(v.c)/100,f=L*n(v.p),h=n(v.n)*n(v.h),m=(n(v.n)+1)*n(v.m),s=(f+h+m+n(v.f))*(1+n(v.i)/100),au=n(v.c)?n(v.r)*.85/n(v.c)*100:0;return big(eu(s,0))+'<p>par personne, une moto chacun</p>'+row('Jours de route',n(v.j)?String(Math.ceil(n(v.k)/n(v.j))):'–')+row('Pleins à prévoir',au?String(Math.ceil(n(v.k)/au)):'–')+row('Autonomie prudente',Math.round(au)+' km')+row('Carburant',eu(f,0))+row('Nuits',eu(h,0))+row('Repas',eu(m,0))+row('Ferry et péages',eu(n(v.f),0))}},
{id:'emploi',nm:'Comparer deux emplois',d:'Le salaire par heure réellement prise, trajets compris.',f:[['a1','A : net par mois (€)'],['b1','B : net par mois (€)'],['a2','A : heures par semaine'],['b2','B : heures par semaine'],['a3','A : trajet aller-retour (min)'],['b3','B : trajet aller-retour (min)'],['a4','A : jours sur place'],['b4','B : jours sur place'],['a5','A : frais de trajet par mois (€)'],['b5','B : frais de trajet par mois (€)']],x:{a1:1900,b1:2050,a2:35,b2:39,a3:30,b3:90,a4:3,b4:5,a5:40,b5:160},
 r:v=>{const k=52/12,g=q=>{const h=(n(v[q+2])+n(v[q+3])/60*n(v[q+4]))*k,s=n(v[q+1])-n(v[q+5]);return{h,s,t:h?s/h:0}},a=g('a'),b=g('b'),e=Math.abs(a.t-b.t)<.005;return big(e?'Égalité':(a.t>b.t?'Offre A':'Offre B'),'ok')+'<p>paie le mieux chaque heure prise</p>'+row('A : par heure réelle',eu(a.t))+row('B : par heure réelle',eu(b.t))+row('A : reste après trajets',eu(a.s,0))+row('B : reste après trajets',eu(b.s,0))+row('A : heures prises par mois',Math.round(a.h)+' h')+row('B : heures prises par mois',Math.round(b.h)+' h')+'<p class="note">Compare aussi les primes, la mutuelle, le télétravail et l’évolution possible.</p>'}},
{id:'lieux',nm:'Préparer un état des lieux',d:'La liste à suivre pièce par pièce, avec les compteurs et les photos.',f:[['s','Sens',['Entrée','Sortie']],['m','Meublé',['Non','Oui']],['p','Pièces, une par ligne','T'],['x','Remarques','w']],x:{s:'Entrée',m:'Non',p:'Entrée\nSéjour\nChambre\nCuisine\nSalle d’eau',x:'deux clés et un badge'},
 r:v=>{const P=lines(v.p).map(x=>x[0]);return big(P.length+(P.length>1?' pièces':' pièce'))+sec('Avant de commencer',['Relever les compteurs d’eau, d’électricité et de gaz, avec photo','Compter les clés et les badges','Tester la lumière, les prises, le chauffage et l’eau chaude',v.s==='Sortie'?'Avoir l’état des lieux d’entrée sous les yeux':'Décrire précisément : « rayure de 10 cm », pas « usé »'])+P.map(p=>{const q=p.toLowerCase(),a=['Murs, sol et plafond','Fenêtres, volets et porte','Prises et éclairage'];if(/cuisine/.test(q))a.push('Évier, joints, plaques et hotte');if(/bain|eau|douche|wc|toilet/.test(q))a.push('Joints, robinets, évacuation, traces d’humidité');if(v.m==='Oui')a.push('Meubles et équipements, un par un');return sec(p,a)}).join('')+(v.x?`<h3>Remarques</h3><p>${esc(v.x)}</p>`:'')+'<p class="note">Fais dater et signer le document final par les deux parties.</p>'}}];

const id=document.querySelector('[data-tool]').dataset.tool,t=T.find(x=>x.id===id),KEY='petits-outils-'+id;
let V={...t.x};try{V={...V,...JSON.parse(localStorage.getItem(KEY)||'{}')}}catch{}
try{const m=location.hash.match(/^#r=(.+)$/);if(m){const d=JSON.parse(decodeURIComponent(m[1]));for(const [f] of t.f)if(typeof d[f]==='string'||typeof d[f]==='number')V[f]=String(d[f]).slice(0,5000);history.replaceState(null,'',location.pathname)}}catch{}
const save=()=>{try{localStorage.setItem(KEY,JSON.stringify(V))}catch{}};
const calc=()=>{$('out').innerHTML=t.r(V)};
function draw(){
 $('form').innerHTML=t.f.filter(x=>x[2]!=='X').map(([f,l,k])=>{const i=`${id}-${f}`,val=esc(V[f]??'');return `<label class="${k==='T'||k==='w'?'w':''}" for="${i}">${esc(l)}`+(Array.isArray(k)?`<select id="${i}" data-f="${f}">${k.map(o=>`<option${esc(o)===val?' selected':''}>${esc(o)}</option>`).join('')}</select>`:k==='T'?`<textarea id="${i}" data-f="${f}">${val}</textarea>`:`<input id="${i}" data-f="${f}" value="${val}" autocomplete="off"${k==='D'?' type="date"':k==='H:'?' type="time"':''}${typeof t.x[f]==='number'?' inputmode="decimal"':''}>`)+'</label>'}).join('');calc()}
$('form').onsubmit=e=>e.preventDefault();
$('form').oninput=e=>{const f=e.target.dataset.f;if(f){V[f]=e.target.value;calc();save()}};
$('clear').onclick=()=>{for(const [f,,k] of t.f)V[f]=k==='X'?1:Array.isArray(k)?k[0]:'';draw();save()};
$('ex').onclick=()=>{V={...t.x};draw();save()};
$('copy').onclick=async e=>{const b=e.currentTarget;try{await navigator.clipboard.writeText(t.nm+'\n\n'+$('out').innerText);b.textContent='Copié'}catch{b.textContent='Copie refusée : sélectionne le texte'}setTimeout(()=>b.textContent='Copier le texte',1800)};
$('share').onclick=async e=>{const b=e.currentTarget,o=b.textContent,d={};for(const [f] of t.f)d[f]=V[f];
 const url=location.origin+location.pathname+'#r='+encodeURIComponent(JSON.stringify(d));
 try{if(navigator.share)await navigator.share({title:document.title,url});else{await navigator.clipboard.writeText(url);b.textContent='Lien copié';setTimeout(()=>b.textContent=o,1800)}}catch(x){if(x.name!=='AbortError'){b.textContent='Partage impossible ici';setTimeout(()=>b.textContent=o,1800)}}};
if(t.btn){const b=document.createElement('button');b.type='button';b.className='btn';b.textContent=t.btn;b.onclick=()=>{V.s=Math.floor(Math.random()*1e9)+1;calc();save()};$('share').before(b);$('share').classList.add('two')}
if(t.live){$('out').setAttribute('aria-live','off');setInterval(calc,1000)}
draw();
}
