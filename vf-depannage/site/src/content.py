# Textes du site VF Dépannage. Aucune promesse non vérifiée : pas de « 24h/24 »,
# pas de prix, pas de délai chiffré, pas d'intervention sur autoroute.
import re, sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'v4'))

SERVICES = [
 ("batterie", "Dépannage batterie", "/depannage-batterie/", "La voiture ne démarre plus. Une assistance au démarrage suffit souvent pour reprendre la route.", "Batterie à plat"),
 ("pneu", "Pneu crevé", "/pneu-creve/", "Pas de roue de secours, écrou bloqué ou véhicule immobilisé&nbsp;: on évalue avec vous la prise en charge.", "Pneu crevé"),
 ("panne", "Panne mécanique", "/panne-voiture/", "Voyant allumé, bruit anormal, voiture qui cale&nbsp;: dépannage sur place quand c’est possible.", "Panne mécanique"),
 ("remorquage", "Remorquage", "/remorquage/", "Le véhicule ne peut plus rouler&nbsp;: transport vers votre garage ou la destination convenue.", "Remorquage"),
]
ALT = {"batterie": "Pinces d’assistance au démarrage branchées sur une batterie de voiture",
       "pneu": "Pneu avant crevé sur une voiture garée, feux de détresse allumés",
       "panne": "Conducteur en gilet jaune au téléphone à côté de sa voiture capot ouvert",
       "remorquage": "Voiture treuillée sur le plateau d’une dépanneuse",
       "arrimage": "Sangle d’arrimage serrée sur la roue d’une voiture chargée sur un plateau",
       "camion": "Dépanneuse plateau transportant une voiture dans une rue du Val-de-Marne"}

def cards():
    import home
    out = []
    for i, s in enumerate(home.CARDS()):
        s = s.replace('/_blob/19ab32fd4be74b19e7f04387eb9e901a', '/img/sangle-arrimage-voiture-plateau-640.jpg').replace('sangle-arrimage-voiture-plateau-640.jpg" alt=""', 'sangle-arrimage-voiture-plateau-640.jpg" alt="' + ALT['arrimage'] + '"').replace(' width="1536" height="1024"', ' width="640" height="427" loading="lazy"')
        s = re.sub(r'^<div style="', f'<div class="card" style="--d:{[0, 140, 280, 420][i]};', s, count=1)
        out.append(s)
    return out

STATEMENT = ("On fait le point avec vous. La <mark>solution</mark>, le <mark>délai</mark> et le <mark>tarif</mark> sont annoncés "
             "avant toute intervention. Pas de surprise, pas de jargon&nbsp;: votre voiture repart, ou elle arrive au bon garage.")
STEPS = [("01", "Vous appelez ou écrivez", "Par téléphone ou sur WhatsApp&nbsp;: votre position, votre véhicule, ce qui se passe."),
         ("02", "On fait le point", "La solution envisagée, le délai et le tarif vous sont annoncés avant d’intervenir."),
         ("03", "Prise en charge", "Après votre accord&nbsp;: dépannage sur place, ou remorquage vers le garage convenu.")]

Q = {
 "types": ("Quels types de dépannage proposez-vous&nbsp;?", "Dépannage sur place, remorquage, assistance batterie et démarrage, pneu crevé ou véhicule immobilisé. Pour les voitures, les utilitaires et les motos, dans tout le Val-de-Marne."),
 "tarif": ("Le délai et le tarif sont-ils annoncés à l’avance&nbsp;?", "Oui. Ils dépendent de votre commune et de la nature de la panne, et vous sont annoncés lors de la prise de contact, une fois la situation évaluée, avant toute intervention."),
 "autoroute": ("Intervenez-vous sur l’autoroute&nbsp;?", "Non. Sur autoroute et sur les voies rapides concédées, seul un dépanneur agréé peut intervenir&nbsp;: utilisez une borne d’urgence ou contactez l’exploitant. En cas de danger immédiat, appelez le 112."),
 "devis": ("Comment demander un devis&nbsp;?", "Appelez le 07 43 77 19 99, ou décrivez votre situation sur WhatsApp&nbsp;: vous vérifiez le message avant de l’envoyer, puis nous revenons vers vous avec la solution, le délai et le tarif."),
 "vehicules": ("Dépannez-vous les motos et les utilitaires&nbsp;?", "Oui&nbsp;: voitures, utilitaires et motos, dépannés sur place ou remorqués selon la situation. Pour un utilitaire, précisez le modèle à l’appel."),
 "zone": ("Intervenez-vous en dehors du Val-de-Marne&nbsp;?", "Oui, dans les huit départements d’Île-de-France selon disponibilité. Appelez-nous&nbsp;: on vous dit tout de suite si l’on peut venir."),
 "infos": ("Que faut-il préparer avant d’appeler&nbsp;?", "Votre position la plus précise possible, le modèle du véhicule, et ce qui se passe (voyants, bruits, ce que fait la voiture). Sur WhatsApp, vous pouvez partager votre position."),
 "parking": ("Pouvez-vous intervenir dans un parking souterrain&nbsp;?", "Cela dépend de la hauteur d’accès et de l’emplacement du véhicule. Dites-le dès l’appel, avec la hauteur indiquée à l’entrée&nbsp;: on vous dit si c’est possible et comment."),
 "accident": ("Et après un accident&nbsp;?", "S’il y a des blessés ou un danger, appelez d’abord le 112. Une fois la situation sécurisée et le constat rempli, nous pouvons remorquer le véhicule vers le garage de votre choix."),
 "assurance": ("Mon assurance a une assistance, que faire&nbsp;?", "Votre contrat peut prévoir une assistance avec ses propres dépanneurs&nbsp;: vérifiez-le d’abord. Si vous préférez nous appeler directement, on vous annonce le tarif avant d’intervenir."),
}
FAQ_HOME = [Q[k] for k in ("types", "tarif", "autoroute", "devis", "vehicules")]
# Accueil Paris / Île-de-France (en ligne depuis le 15/12)
FAQ_HOME[0] = (Q["types"][0], Q["types"][1].replace("dans tout le Val-de-Marne.", "à Paris et dans toute l’Île-de-France."))

# Bloc « Avant d’appeler » de /panne-voiture/ (en ligne, repris tel quel)
INFOS_APPEL = """<section class="wrap sec sec--b" aria-labelledby="t-infos-appel">
<p class="eyebrow">AVANT D’APPELER</p><h2 class="h2" id="t-infos-appel">Quelles informations donner pour être dépanné&nbsp;?</h2>
<p class="lead">Une fois en sécurité, préparez ces informations pour expliquer votre panne au téléphone ou sur WhatsApp.</p>
<ul><li><strong>Où vous êtes :</strong> commune et adresse, ou un repère facile à trouver. Dans un parking, précisez l’entrée, le niveau et la hauteur maximale affichée.</li>
<li><strong>Votre véhicule :</strong> modèle, voiture ou utilitaire, et ce qui s’est passé : bruit, voyant, moteur qui ne démarre plus ou panne en roulant.</li>
<li><strong>Votre assistance :</strong> si vous comptez sur votre assurance, contactez son service d’assistance pour vérifier les conditions avant d’engager des frais.</li></ul>
<p>À Orly, consultez aussi notre page <a class="link" href="/depannage-orly/">dépannage auto à Orly</a> pour retrouver les options d’intervention.</p>
</section>
"""
FAQ_ZONE = [Q[k] for k in ("zone", "tarif", "infos", "autoroute")]
FAQ_ALL = [Q[k] for k in ("types", "tarif", "devis", "infos", "vehicules", "zone", "parking", "accident", "assurance", "autoroute")]

SVC = {
"batterie": dict(
  title="Dépannage batterie Val-de-Marne (94) | VF Dépannage",
  desc="Voiture qui ne démarre plus ? Assistance au démarrage sur place dans le Val-de-Marne. Les bons gestes en attendant, délai et tarif annoncés à l’appel.",
  eyebrow="BATTERIE · DÉMARRAGE · VAL-DE-MARNE", h1="Dépannage batterie dans le <span class=\"nw\"><span class=\"amber\">Val‑de‑Marne</span>.</span>",
  lead="La voiture ne démarre plus, le démarreur claque ou rien ne s’allume&nbsp;: une assistance au démarrage suffit souvent. Sinon, on organise la suite avec vous.",
  signes_t="Une batterie qui lâche, ça s’entend.",
  intro="<p>Froid, voiture restée plusieurs jours sans rouler, plafonnier oublié, batterie en fin de vie&nbsp;: la panne de batterie est la plus fréquente. Elle se règle souvent sur place, en quelques minutes.</p>",
  signes=["Le démarreur tourne lentement, ou ne fait qu’un «&nbsp;clic&nbsp;».", "Les voyants s’allument faiblement, ou clignotent.", "Rien ne s’allume, la clé ou le badge ne répond plus.", "La voiture a dormi plusieurs jours, ou il fait très froid."],
  statement="Une batterie à plat ne veut pas dire une batterie <mark>morte</mark>. On essaie d’abord de <mark>redémarrer</mark>, on vérifie que le moteur tient, et seulement ensuite on parle de la suite.",
  gestes=[("Coupez tout ce qui consomme.", "Phares, chauffage, radio, chargeurs&nbsp;: chaque appareil allumé vide un peu plus la batterie."),
          ("N’insistez pas sur le démarreur.", "Plusieurs tentatives de suite vident la batterie et fatiguent le démarreur. Une ou deux, pas plus."),
          ("Notez ce que fait la voiture.", "Un clic, un bruit de crécelle, rien du tout&nbsp;? Ça nous aide à savoir si c’est bien la batterie."),
          ("Électrique ou hybride&nbsp;? Dites-le.", "Ces voitures ont aussi une batterie 12&nbsp;V qui peut se décharger&nbsp;: la marche à suivre est différente.")],
  fait_t="Assistance au démarrage, sur place.",
  fait=["Démarrage avec un booster, sans avoir besoin d’une autre voiture.", "Vérification que le moteur tient le ralenti avant de vous laisser repartir.", "Si la voiture ne repart pas&nbsp;: remorquage vers votre garage."],
  limites_t="Après le démarrage.",
  limites=["Roulez au moins une vingtaine de minutes sans couper le moteur pour recharger.", "Si la panne revient, faites tester la batterie et l’alternateur par un garage.", "Parking souterrain&nbsp;: précisez-le à l’appel, avec la hauteur d’accès."],
  ou="Partout dans le Val-de-Marne.",
  faq=[("Combien de temps rouler après un démarrage assisté&nbsp;?", "Au moins une vingtaine de minutes, sans couper le moteur, pour que l’alternateur recharge la batterie. Si la voiture refuse de redémarrer ensuite, la batterie ou l’alternateur sont à contrôler."),
       ("Une voiture électrique peut-elle avoir une panne de batterie&nbsp;?", "Oui&nbsp;: la petite batterie 12&nbsp;V qui alimente l’électronique peut se décharger, même si la batterie de traction est pleine. Précisez-le à l’appel."),
       Q["parking"], Q["tarif"]]),
"pneu": dict(
  title="Pneu crevé Val-de-Marne (94) : dépannage | VF Dépannage",
  desc="Pneu crevé, pas de roue de secours ou écrou antivol bloqué dans le Val-de-Marne ? On évalue avec vous la solution. Délai et tarif annoncés à l’appel.",
  eyebrow="CREVAISON · ROUE · VAL-DE-MARNE", h1="Pneu crevé dans le <span class=\"nw\"><span class=\"amber\">Val‑de‑Marne</span>.</span>",
  lead="Crevaison, pneu à plat, pas de roue de secours ou écrou antivol bloqué&nbsp;: on évalue avec vous la meilleure solution, sur place ou en remorquage.",
  signes_t="Crevaison&nbsp;: ne roulez pas à plat.",
  intro="<p>Rouler quelques centaines de mètres sur un pneu à plat suffit à abîmer la jante et le flanc&nbsp;: le pneu n’est alors plus réparable. Arrêtez-vous dès que vous pouvez le faire en sécurité.</p>",
  signes=["La voiture tire d’un côté, le volant vibre.", "Le voyant de pression des pneus s’allume.", "Un bruit de claquement ou de frottement régulier.", "Le pneu est visiblement à plat à l’arrêt."],
  statement="Pas de roue de secours, pas de clé antivol, pas de <mark>problème</mark>&nbsp;: dites-le dès l’appel, on adapte la <mark>solution</mark>.",
  gestes=[("Arrêtez-vous en lieu sûr.", "Un parking, une rue calme, un bas-côté large&nbsp;: pas au milieu d’un carrefour ni sur une voie rapide."),
          ("Feux de détresse et gilet.", "Gilet avant de sortir, triangle seulement si vous pouvez le poser sans danger."),
          ("Regardez dans le coffre.", "Roue de secours, galette, kit anticrevaison, clé de l’écrou antivol (souvent dans la boîte à gants)."),
          ("Envoyez une photo.", "Sur WhatsApp, une photo du pneu et votre position nous font gagner du temps.")],
  fait_t="Selon ce que vous avez à bord.",
  fait=["Pose de votre roue de secours ou de votre galette.", "Pas de roue de secours ou roue abîmée&nbsp;: remorquage vers un garage ou un centre pneus.", "On vous dit si votre kit anticrevaison est utilisable sur ce type de crevaison."],
  limites_t="Bon à savoir.",
  limites=["Galette&nbsp;: vitesse limitée (souvent 80&nbsp;km/h), à remplacer rapidement.", "Sans la clé de l’écrou antivol, le démontage peut demander un passage en garage.", "Un pneu abîmé sur le flanc ne se répare pas&nbsp;: il faut le remplacer."],
  ou="Une crevaison, où que vous soyez dans le 94.",
  faq=[("Je n’ai pas de roue de secours, que faire&nbsp;?", "C’est de plus en plus courant. Selon la crevaison, le véhicule est remorqué vers un garage ou un centre pneus de votre choix. Dites-le dès l’appel."),
       ("Je n’ai pas la clé de l’écrou antivol.", "Précisez-le à l’appel&nbsp;: cela change la solution. Sans la clé, le démontage demande souvent un outillage de garage, et donc un remorquage."),
       ("Puis-je rouler avec un kit anticrevaison&nbsp;?", "Seulement pour une petite crevaison sur la bande de roulement, à vitesse réduite et sur une courte distance. Faites contrôler le pneu rapidement."),
       Q["tarif"]]),
"panne": dict(
  title="Panne voiture Val-de-Marne (94) : dépannage | VF Dépannage",
  desc="Voyant moteur, bruit anormal, voiture qui cale dans le Val-de-Marne ? On fait le point au téléphone, dépannage sur place quand c’est possible, sinon remorquage.",
  eyebrow="PANNE · VOYANT · VAL-DE-MARNE", h1="Panne de voiture dans le <span class=\"nw\"><span class=\"amber\">Val‑de‑Marne</span>.</span>",
  lead="Voyant moteur, bruit anormal, fumée, perte de puissance ou voiture qui cale&nbsp;: on fait le point au téléphone, on dépanne sur place quand c’est possible, sinon on remorque.",
  signes_t="Le tableau de bord vous parle.",
  intro="<p>Un voyant <strong>orange</strong> invite à faire contrôler la voiture rapidement. Un voyant <strong>rouge</strong> demande de s’arrêter dès que possible, moteur coupé&nbsp;: huile, température, freins, charge.</p>",
  signes=["Un voyant rouge s’allume&nbsp;: huile, température, freinage, batterie.", "La voiture perd de la puissance ou passe en mode dégradé.", "Fumée, odeur de brûlé ou de liquide chaud.", "Le moteur cale et ne redémarre plus."],
  statement="On ne promet pas de miracle au bord de la route. On vous dit <mark>honnêtement</mark> si la panne se règle <mark>sur place</mark>, ou s’il vaut mieux aller au garage.",
  gestes=[("Voyant rouge&nbsp;: arrêtez-vous.", "Dès que possible, en lieu sûr, et coupez le moteur. Continuer peut aggraver la panne."),
          ("Fumée ou odeur de brûlé&nbsp;: éloignez-vous.", "Sortez tous les occupants et restez à distance du véhicule."),
          ("N’ouvrez pas le radiateur à chaud.", "Le liquide sous pression peut brûler gravement. Attendez que le moteur refroidisse."),
          ("Erreur de carburant&nbsp;: ne démarrez pas.", "Ne mettez pas le contact. Le réservoir doit être vidangé&nbsp;: le véhicule sera remorqué.")],
  fait_t="Sur place, quand c’est possible.",
  fait=["Diagnostic simple avec vous, au téléphone puis sur place.", "Dépannage sur place quand la panne le permet.", "Sinon&nbsp;: remorquage vers votre garage ou le garage convenu."],
  limites_t="Ce qu’on vous dira franchement.",
  limites=["Certaines pannes demandent un atelier&nbsp;: on ne bricole pas au bord de la route.", "Une voiture en mode dégradé peut rouler, mais pas longtemps&nbsp;: on vous conseille.", "Le tarif est annoncé avant, qu’on répare sur place ou qu’on remorque."],
  ou="Une panne, partout dans le 94.",
  faq=[("Réparez-vous sur place&nbsp;?", "Quand la panne le permet, oui. Sinon, le véhicule est remorqué vers votre garage ou le garage convenu. Dans les deux cas, le tarif est annoncé avant."),
       ("Je me suis trompé de carburant.", "Ne démarrez pas et, si possible, ne mettez pas le contact. Le réservoir doit être vidangé en garage&nbsp;: nous remorquons le véhicule."),
       ("Voyant orange ou rouge&nbsp;: quelle différence&nbsp;?", "Orange&nbsp;: à faire contrôler rapidement, vous pouvez en général rouler prudemment. Rouge&nbsp;: arrêtez-vous dès que possible et coupez le moteur."),
       Q["tarif"]]),
"remorquage": dict(
  title="Remorquage voiture Val-de-Marne (94) | VF Dépannage",
  desc="Véhicule qui ne peut plus rouler dans le Val-de-Marne ? Chargement sur plateau et transport vers votre garage ou la destination convenue. Tarif annoncé avant.",
  eyebrow="REMORQUAGE · PLATEAU · VAL-DE-MARNE", h1="Remorquage voiture dans le <span class=\"nw\"><span class=\"amber\">Val‑de‑Marne</span>.</span>",
  lead="Le véhicule ne peut plus rouler&nbsp;: chargement sur plateau et transport vers votre garage, votre domicile ou la destination convenue.",
  signes_t="Quand il faut remorquer.",
  intro="<p>Panne qui ne se règle pas sur place, accident, roue impossible à changer, erreur de carburant, véhicule à déplacer jusqu’à un garage&nbsp;: le remorquage sur plateau transporte le véhicule sans le faire rouler.</p>",
  signes=["La voiture ne démarre pas malgré une assistance au démarrage.", "Après un accident, une fois le constat rempli.", "Roue ou pneu impossible à remplacer sur place.", "Erreur de carburant, voyant rouge, moteur qui chauffe."],
  statement="Votre voiture voyage <mark>à plat</mark>, sanglée sur le plateau, jusqu’au garage que <mark>vous</mark> avez choisi.",
  gestes=[("Retirez vos affaires de valeur.", "Papiers, objets visibles, siège enfant si vous en avez besoin."),
          ("Préparez clés et carte grise.", "Et la clé de l’écrou antivol si vous l’avez."),
          ("Choisissez la destination.", "Votre garage, une concession, votre domicile&nbsp;: vérifiez qu’il pourra réceptionner le véhicule."),
          ("Précisez l’accès.", "Parking souterrain, rue étroite, véhicule accidenté&nbsp;: dites-le dès l’appel.")],
  fait_t="Chargement sur plateau.",
  fait=["Voitures, utilitaires légers et motos.", "Véhicule sanglé roues au plateau, sans le faire rouler.", "Transport dans le 94 et en Île-de-France selon disponibilité."],
  limites_t="Avant de partir.",
  limites=["Utilitaire&nbsp;: précisez le modèle et le poids à l’appel.", "Garage fermé à l’arrivée&nbsp;: prévenez-le, ou convenez d’une autre destination.", "Le tarif dépend de la distance&nbsp;: il est annoncé avant le chargement."],
  ou="Remorquage depuis toutes les communes du 94.",
  faq=[("Où pouvez-vous emmener mon véhicule&nbsp;?", "Vers votre garage, une concession, votre domicile ou tout autre lieu convenu, dans le Val-de-Marne et en Île-de-France selon disponibilité."),
       Q["accident"],
       ("Remorquez-vous les utilitaires&nbsp;?", "Oui, les utilitaires légers. Précisez le modèle et le poids à l’appel pour qu’on vous confirme la prise en charge."),
       Q["tarif"]]),
}

# ---------------------------------------------------------------- pages commune
def _list(xs):
    xs = list(xs)
    return xs[0] if len(xs) == 1 else ', '.join(xs[:-1]) + ' et ' + xs[-1]
def _a(c): return ('au ' + c[3:]) if c.startswith('Le ') else ('à ' + c)
def _de(c):
    if c.startswith('Le '): return 'du ' + c[3:]
    return ('d’' + c) if c[0] in 'AEIOUÉÎ' else ('de ' + c)

def commune_lead(c, d):
    cp, sec, vois, axes, tr, rep = d
    if c == 'Ablon-sur-Seine':
        return 'Ablon-sur-Seine, c’est notre base. Batterie, pneu crevé, panne ou remorquage&nbsp;: on fait le point avec vous, et la solution, le délai et le tarif sont annoncés avant toute intervention.'
    r = f' Que vous soyez vers {rep[0]} ou ailleurs dans la commune,' if rep else ''
    return f'Batterie à plat, pneu crevé, panne ou remorquage {_a(c)} ({cp}).{r} on fait le point avec vous, et la solution, le délai et le tarif sont annoncés avant toute intervention.'.replace(', on', ', on').replace('. on', '. On')

def commune_statement(c, d):
    cp, sec, vois, axes, tr, rep = d
    if c == 'Ablon-sur-Seine':
        return 'Ici, on est <mark>chez nous</mark>. Ablon-sur-Seine est notre base&nbsp;: c’est d’ici que partent nos interventions dans tout le <mark>Val-de-Marne</mark>.'
    if vois:
        return f'{c}, {_list(vois[:3])}&nbsp;: dans le secteur <mark>{sec.lower()}</mark> du Val-de-Marne, on connaît les <mark>rues</mark>, les accès et les endroits où l’on peut charger un véhicule.'
    return f'{c}, dans le secteur <mark>{sec.lower()}</mark> du Val-de-Marne&nbsp;: on connaît les <mark>rues</mark> et les accès.'

def commune_local(c, d):
    cp, sec, vois, axes, tr, rep = d
    cards = []
    if rep:
        tags = ''.join(f'<li>{x[0].upper() + x[1:]}</li>' for x in rep)
        cards.append(f'<div class="panel"><p class="eyebrow">QUARTIERS ET REPÈRES</p><h3 class="h3">Dites-nous où vous êtes.</h3><p class="muted" style="margin:10px 0 16px">Un repère connu nous fait gagner du temps&nbsp;: nom de rue, commerce, arrêt de bus ou station.</p><ul class="tags">{tags}</ul></div>')
    if axes:
        fast = [a for a in axes if a.split()[0] in ('A4', 'A6', 'A86', 'A106', 'N104') or a.startswith('boulevard périphérique')]
        tags = ''.join(f'<li>{x}</li>' for x in axes)
        rule = ('Sur les autoroutes et voies rapides (' + _list(sorted(set(a.split(' (')[0] for a in fast))) + '), seul un dépanneur agréé peut intervenir&nbsp;: utilisez une borne d’urgence. Dès la sortie, on prend le relais.') if fast else 'Sur ces axes très circulés, arrêtez-vous dans une rue adjacente ou sur un parking si la voiture roule encore&nbsp;: le chargement est plus sûr.'
        if c == 'Orly':
            rule = 'Suivez la signalisation et utilisez une borne d’urgence si elle est accessible sans risque.'
        cards.append(f'<div class="panel"><p class="eyebrow">AXES</p><h3 class="h3">Les grands axes.</h3><ul class="tags" style="margin:14px 0 16px">{tags}</ul><p class="muted">{rule}</p></div>')
    if tr:
        tags = ''.join(f'<li>{x}</li>' for x in tr)
        cards.append(f'<div class="panel"><p class="eyebrow">TRANSPORTS</p><h3 class="h3">Si la voiture reste sur place.</h3><ul class="tags" style="margin:14px 0 16px">{tags}</ul><p class="muted">Pratique si vous devez laisser le véhicule et repartir en attendant le remorquage&nbsp;: précisez-le à l’appel, on convient de la remise des clés.</p></div>')
    tip = _tip(c, d)
    cards.append(f'<div class="panel panel--dark"><p class="eyebrow eyebrow--amber">CONSEIL LOCAL</p><h3 class="h3" style="margin-bottom:12px">{tip[0]}</h3><p class="muted muted--inv">{tip[1]}</p></div>')
    return ''.join(cards)

def _tip(c, d):
    cp, sec, vois, axes, tr, rep = d
    txt = ' '.join(rep).lower()
    if c in ('Rungis',):
        return ('Marché international&nbsp;: accès réglementé.', 'Dans l’enceinte du MIN, l’accès est contrôlé&nbsp;: indiquez votre pavillon ou votre porte d’entrée, on organise l’intervention en conséquence.')
    if c in ('Orly',):
        return ('Près de l’aéroport.', 'Dans un parking officiel ou au dépose-minute de Paris-Orly, utilisez l’interphone du parking&nbsp;: l’<a href="https://www.extime.com/fr/paris/parking/assistance-parking">assistance Paris Aéroport</a> est joignable 24 h/24 et 7 j/7, notamment pour une batterie à plat. Dans un parking privé, contactez son gestionnaire et vérifiez les conditions d’accès. Hors de l’enceinte de l’aéroport, si le véhicule est déjà en sécurité, appelez VF Dépannage en précisant l’emplacement et l’accès.')
    if 'seine' in txt or 'marne' in txt or 'quai' in txt or 'confluent' in txt:
        return ('Sur les quais et bords de l’eau.', 'Les quais sont souvent étroits et très fréquentés&nbsp;: indiquez le côté de la rue et un numéro proche, on prévoit où positionner le plateau.')
    if 'bois' in txt or 'forêt' in txt:
        return ('En lisière de bois.', 'Dans les allées et routes forestières, le repérage est difficile&nbsp;: partagez votre position sur WhatsApp, c’est le plus fiable.')
    if sec in ('Sud-Est', 'Est') and not tr:
        return ('Routes de village et lotissements.', 'Rues étroites, impasses, résidences fermées&nbsp;: dites-nous comment accéder au véhicule et s’il y a un code ou un portail.')
    if tr and any(t.startswith('Métro') for t in tr):
        return ('Ville dense, stationnement serré.', 'Si la voiture est garée en double file ou sur un emplacement de livraison, signalez-le&nbsp;: on adapte l’ordre de passage quand c’est possible.')
    return ('Le bon réflexe.', 'Partagez votre position exacte sur WhatsApp et dites-nous si le véhicule gêne la circulation&nbsp;: on adapte l’intervention.')

def commune_faq(c, d):
    cp, sec, vois, axes, tr, rep = d
    items = [(f'Intervenez-vous {_a(c)}&nbsp;?', f'Oui. {c} ({cp}) fait partie de notre zone d’intervention dans le Val-de-Marne' + (', et c’est notre base.' if c == 'Ablon-sur-Seine' else f', secteur {sec.lower()}. Le délai vous est annoncé à l’appel.'))]
    fast = [a for a in axes if a.split()[0] in ('A4', 'A6', 'A86', 'A106')]
    if c == 'Orly':
        items.append(('Je suis en panne sur l’A106 près d’Orly.', 'Mettez-vous à l’abri si vous pouvez le faire sans danger et suivez la signalisation. Utilisez une borne d’urgence si elle est accessible sans risque. Si vous êtes déjà arrêté en sécurité sur une voie locale hors de l’aéroport, vous pouvez appeler VF Dépannage.'))
    elif fast:
        items.append((f'Je suis en panne sur l’{fast[0].split()[0]} près {_de(c)}.', f'Sur l’{fast[0].split()[0]}, seul un dépanneur agréé peut intervenir&nbsp;: utilisez une borne d’urgence ou le numéro d’urgence de l’exploitant. Si vous avez pu sortir et vous arrêter dans {c}, appelez-nous.'))
    if vois:
        items.append((f'Et dans les communes autour {_de(c)}&nbsp;?', f'Oui&nbsp;: {_list(vois)} font aussi partie de notre zone. Toutes les communes du Val-de-Marne sont couvertes.'))
    items.append((f'Pouvez-vous remorquer ma voiture vers un garage {_a(c)}&nbsp;?', f'Oui, vers le garage de votre choix {_a(c)} ou ailleurs en Île-de-France. Vérifiez qu’il pourra réceptionner le véhicule, et précisez l’adresse à l’appel.'))
    return items

# Ce qui fait varier le tarif (aucun chiffre tant que le client ne les a pas validés)
PRIX = {
  "batterie": ["La distance entre Ablon-sur-Seine et l’endroit où se trouve la voiture.", "L’accès&nbsp;: rue, parking aérien, parking souterrain (hauteur), cour fermée.", "Le résultat&nbsp;: un simple démarrage, ou un remorquage si la voiture ne repart pas.", "Le moment de l’appel&nbsp;: en journée, le soir ou le week-end."],
  "pneu": ["La présence d’une roue de secours ou d’une galette en état.", "Un écrou antivol sans sa clé, ou des écrous grippés.", "L’endroit&nbsp;: bord de route, parking, accès difficile.", "Le besoin d’un transport si la roue ne peut pas être changée sur place."],
  "panne": ["Ce qui se passe&nbsp;: une intervention rapide sur place ou un passage en atelier.", "Le type de véhicule&nbsp;: voiture, utilitaire, moto, électrique ou hybride.", "La distance depuis Ablon-sur-Seine.", "Le moment de l’appel&nbsp;: en journée, le soir ou le week-end."],
  "remorquage": ["La distance jusqu’au garage ou à la destination choisie.", "Le véhicule&nbsp;: gabarit, poids, roues bloquées, boîte automatique.", "L’accès&nbsp;: parking souterrain, rue étroite, véhicule accidenté.", "Le moment de l’appel&nbsp;: en journée, le soir ou le week-end."],
}
