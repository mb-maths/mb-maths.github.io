#!/usr/bin/env python3
"""Génère le site statique MBMaths (GitHub Pages) à partir des données de la maquette."""
import html, json, os, sys

OUT = sys.argv[1]
E = html.escape

SITE = 'MBMaths'
ACCENT = '#1F6B4F'

TITLES = ['Calcul littéral et équations', 'Ensembles de nombres, puissances et racines carrées', 'Repérage dans le plan',
          'Intervalles, valeur absolue et inéquations', 'Notion de fonction', 'Information chiffrée : proportions et évolutions',
          'Vecteurs II : colinéarité et déterminant', 'Arithmétique', 'Fonctions affines',
          'Statistiques I : indicateurs de position et de dispersion', 'Variations et extrémums d’une fonction', 'Fonctions de référence',
          'Signe d’une fonction, équations et inéquations produit-quotient', 'Droites du plan', 'Statistiques II : séries regroupées en classes',
          'Croisement de deux variables qualitatives', 'Probabilités et probabilités conditionnelles', 'Optimisation, géométrie dans l’espace et synthèse']
N, F, G, S = 'Nombres et calculs', 'Fonctions', 'Géométrie', 'Statistiques et probabilités'
THEMES = [N, N, G, N, F, N, G, N, F, S, F, F, F, G, S, S, S, G]
READY = 5      # chapitres en ligne
CURRENT = 5    # chapitre en cours


def view(i): return f'https://drive.google.com/file/d/{i}/view'
def dl(i): return f'https://drive.google.com/uc?export=download&id={i}'
def doc(title, sub, i, corr=None, tag=None): return dict(title=title, sub=sub, id=i, corr=corr, tag=tag)


DATA = {
    1: dict(intro='Développer, factoriser avec les identités remarquables, résoudre des équations et isoler une variable dans une formule.',
            cours=[doc('Cours complet', 'PDF', '15yGm6cSghnWbepaFGlWcyqSaQBo-yFai'), doc('Activité d’introduction', 'PDF', '1CkxtN_15EBQN1SKQDkjuaDq_wLiWqLS8')],
            exos=[], plus=[]),
    2: dict(intro='Les ensembles ℕ, ℤ, 𝔻, ℚ et ℝ, le vocabulaire des ensembles, le calcul sur les fractions, les puissances et les racines carrées.',
            cours=[doc('Cours complet', 'PDF', '1keYPLMHlRyyjuF6pA0OsLG6XXDstO6oe')],
            exos=[doc('Feuille d’exercices', 'PDF · avec corrigé', '1h0uH1V-A2GZZYgTiRscuw1ywYwDionNp', '1hdMTW_PAilGcteairgMZ9xUJGRfF-Ufo'),
                  doc('Fiche de remédiation', 'PDF · exercices corrigés et expliqués', '1gTYQZdHkAaBl4tDKU44P5jKL_8govbmn')],
            plus=[]),
    3: dict(intro='Repérage dans le plan : lire des coordonnées, calculer un milieu et une distance, reconnaître un parallélogramme et des points alignés.',
            cours=[doc('Cours complet', 'PDF', '1humkr8BuEviOMwibTVM7zP3uEDTTiZ9R'), doc('Cours à compléter', 'PDF · version à trous', '1vKpNC_i5yr9u3UXUfXWLHTtvsN4A4Hd_'),
                   doc('Activité d’introduction', 'PDF · avec corrigé', '1BVr8UHRtIpkfTv2AAkcX6A2cNactaLPo', '1my30X2I8SOQ7dflOv6ZQKoloUtSJyazW')],
            exos=[doc('Feuille d’exercices', 'PDF', '15pwLED4RUdy6-smgQgfbOQYNFClQKlIO'),
                  doc('Fiche « Si… alors je fais »', 'PDF · une méthode et un modèle de rédaction pour chaque question', '1ew5HUlHeeaY6ZQY3Jt_Bk8Y19sYk8TXn'),
                  doc('Plan de travail : préparer l’évaluation', 'PDF · avec corrigé', '1XlbqwWWGP4lxwrKk6mb0ZAbwPq0HvsZs', '1CL0yuVtBw_UX-ypIHj7Ec-q0633UHyeV')],
            plus=[doc('Objectif 1re spé', 'En autonomie, pour préparer la spécialité maths.', '1pVgys6rFVrfcvBIplRXid78ktU5dHyn9', tag='Livret')]),
    4: dict(intro='Les intervalles de ℝ, la valeur absolue comme distance, les règles sur les inégalités et les inéquations du premier degré.',
            cours=[doc('Cours complet', 'PDF', '1N9fp3FzH-sQUeNYN_jWQaYeGLxWAeaZi'), doc('Cours à compléter', 'PDF · version à trous', '16BdZJtRJma6FdSU_CY-EaGYptVx2UNMO'),
                   doc('Activité d’introduction', 'PDF', '10IEH4kGa35gbYomma6nQDqy5rAasgRFi')],
            exos=[doc('Feuille d’exercices', 'PDF · avec corrigé', '1-amTe3OirnyCRD2k9Sfkd0zEEE-4c7fv', '1GjFElDCYsblEQ6NmoMkuaY5PtRYMfjLx'),
                  doc('Préparation à l’évaluation', 'PDF · avec corrigé', '1hNlsqDyOOvfQvaOX_E849r5Vsz5Y-b8i', '10GMs3BWfmm2LpD-DwdmGQ3xRsMh5VovV')],
            plus=[doc('Objectif 1re spé', 'En autonomie, pour préparer la spécialité maths.', '1APMzEcgTUEiSEnDFc1Cy929vZBc1OyC2', tag='Livret')]),
    5: dict(intro='Image et antécédents, ensemble de définition, courbe représentative, lectures graphiques et résolutions graphiques d’équations et d’inéquations.',
            cours=[doc('Cours complet', 'PDF', '1RG3eFnMbdMXTiLYEUQOJ-_VWHBY0fUMB'), doc('Activité d’introduction : le vol du drone', 'PDF · avec GeoGebra', '1zX9RWPFRMC9n5CCUOReYKBK787NJj9aA')],
            exos=[doc('Feuille d’exercices', 'PDF · niveaux Consolider, S’entraîner, Approfondir', '12efqR-q4JT8g5rWwCt598qUs7bsR67y8')],
            plus=[]),
}

QUIZ = {
    1: [['Développer (x + 3)² donne :', ['x² + 9', 'x² + 6x + 9', 'x² + 3x + 9', 'x² + 6x + 6'], 1],
        ['Une factorisation de x² − 25 est :', ['(x − 5)²', 'x(x − 25)', '(x − 5)(x + 5)', '(x − 25)(x + 1)'], 2],
        ['La solution de 3x − 4 = x + 6 est :', ['x = 5', 'x = 2,5', 'x = 1', 'x = −5'], 0],
        ['Les solutions de (x − 2)(2x + 6) = 0 sont :', ['−2 et 3', '2 et 3', '2 seulement', '2 et −3'], 3],
        ['Les solutions de x² = 16 sont :', ['4 seulement', '−4 et 4', '8', '256'], 1],
        ['Si U = RI (avec R ≠ 0), alors I est égal à :', ['R ÷ U', 'U × R', 'U ÷ R', 'U − R'], 2]],
    2: [['Le plus petit ensemble auquel appartient 3/4 est :', ['ℕ', 'ℤ', '𝔻', 'ℚ'], 2],
        ['√50 s’écrit aussi :', ['5√2', '25√2', '2√5', '10√5'], 0],
        ['2³ × 2⁴ est égal à :', ['2¹²', '4⁷', '2¹', '2⁷'], 3],
        ['A = {1 ; 2 ; 3} et B = {2 ; 3 ; 4}. A ∩ B est égal à :', ['{1 ; 2 ; 3 ; 4}', '{2 ; 3}', '{1 ; 4}', '∅'], 1],
        ['1/3 + 1/6 est égal à :', ['2/9', '1/9', '1/2', '2/6'], 2],
        ['Lequel de ces nombres est irrationnel ?', ['√9', '1/3', '0,25', '√2'], 3]],
    3: [['A(2 ; −1) et B(4 ; 5). Le milieu de [AB] a pour coordonnées :', ['(3 ; 2)', '(1 ; 3)', '(6 ; 4)', '(3 ; 3)'], 0],
        ['Dans un repère orthonormé, A(1 ; 2) et B(4 ; 6). La distance AB vaut :', ['7', '5', '√7', '25'], 1],
        ['Quel point est sur l’axe des ordonnées ?', ['(3 ; 0)', '(3 ; 3)', '(0 ; 3)', '(1 ; −1)'], 2],
        ['ABCD est un parallélogramme si et seulement si :', ['AB = CD', '[AB] et [CD] ont le même milieu', 'AC = BD', '[AC] et [BD] ont le même milieu'], 3],
        ['Le symétrique de A(1 ; 3) par rapport à K(2 ; 0) est :', ['(3 ; −3)', '(1,5 ; 1,5)', '(−1 ; 3)', '(3 ; 3)'], 0],
        ['AB = 3, BC = 4 et AC = 5. Le triangle ABC est :', ['équilatéral', 'rectangle en A', 'rectangle en B', 'isocèle'], 2]],
    4: [['L’ensemble des réels x tels que −2 < x ≤ 3 est :', ['[−2 ; 3[', ']−2 ; 3]', '[−2 ; 3]', ']−2 ; 3['], 1],
        ['|−7| est égal à :', ['−7', '0', '7', '49'], 2],
        ['Les solutions de |x − 3| ≤ 2 forment l’intervalle :', ['[1 ; 5]', '[−1 ; 5]', '[3 ; 5]', ']1 ; 5['], 0],
        ['Les solutions de −2x > 6 sont les réels x tels que :', ['x > −3', 'x < 3', 'x > 3', 'x < −3'], 3],
        ['[−1 ; 4] ∩ [2 ; 6] est égal à :', ['[−1 ; 6]', '[2 ; 4]', '[2 ; 6]', '∅'], 1],
        ['La distance entre −2 et 5 est :', ['3', '−7', '7', '10'], 2]],
    5: [['f(x) = x² − 3. L’image de −2 par f est :', ['−7', '1', '7', '−1'], 1],
        ['f(x) = −2x + 5. L’antécédent de 11 par f est :', ['−3', '3', '−17', '8'], 0],
        ['Par une fonction, un nombre de l’ensemble de définition a :', ['zéro ou une image', 'une seule image', 'deux images', 'autant d’images qu’on veut'], 1],
        ['L’ensemble de définition de f(x) = 1 / (x − 4) est :', ['ℝ', '[4 ; +∞[', 'ℝ privé de 4', ']4 ; +∞['], 2],
        ['f(x) = x² − 2x. Le point A(3 ; 3) appartient-il à la courbe de f ?', ['Oui, car f(3) = 3', 'Non, car f(3) = 9', 'Non, car f(3) = −3', 'On ne peut pas savoir'], 0],
        ['Pour résoudre graphiquement f(x) = 2, on lit :', ['l’ordonnée du point d’abscisse 2', 'les abscisses des points de la courbe d’ordonnée 2', 'le point où la courbe coupe l’axe des abscisses', 'l’image de 2'], 1]],
}

GLOSSARY = [
    ('Image', 'Le nombre f(x) associé à x par la fonction f.'),
    ('Antécédent', 'Un nombre x tel que f(x) est égal à la valeur donnée. Un nombre peut avoir plusieurs antécédents, ou aucun.'),
    ('Coefficient directeur', 'Le nombre m dans y = mx + p. Il donne la pente de la droite.'),
    ('Ordonnée à l’origine', 'Le nombre p dans y = mx + p : la droite coupe l’axe des ordonnées au point (0 ; p).'),
    ('Intervalle', 'L’ensemble des nombres réels compris entre deux bornes, par exemple [2 ; 5[.'),
    ('Vecteurs colinéaires', 'Deux vecteurs de même direction. u(x ; y) et v(x′ ; y′) sont colinéaires si xy′ − x′y = 0.'),
    ('Médiane', 'La valeur qui partage une série ordonnée en deux groupes de même effectif.'),
    ('Fréquence', 'L’effectif d’une valeur divisé par l’effectif total.'),
]


def chap_url(n): return f'seconde-chapitre-{n}.html'


ICON_DOC = '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="#16161A" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M14 3H7a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2V8z"/><path d="M14 3v5h5"/></svg>'
ICON_DL = '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="#16161A" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 4v11M7 10l5 5 5-5M5 20h14"/></svg>'
ICON_ARROW = '<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="#16161A" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M7 17L17 7M9 7h8v8"/></svg>'
ICON_SEARCH = '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="#5F5F66" stroke-width="1.8" stroke-linecap="round" aria-hidden="true" style="flex:none"><circle cx="11" cy="11" r="7"/><path d="M20 20l-4-4"/></svg>'
ICON_INFO = '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="#5F5F66" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" style="flex:none"><circle cx="12" cy="12" r="9"/><path d="M12 8v5M12 16h.01"/></svg>'


def page(title, desc, active, body):
    nav = [('seconde.html', 'Seconde', 'seconde'), ('outils.html', 'Boîte à outils', 'outils')]
    links = '\n'.join(f'<a href="{h}"{" aria-current=\"page\"" if k == active else ""}>{E(l)}</a>' for h, l, k in nav)
    full = f'{title} · {SITE}' if title != SITE else f'{SITE} · Les maths, simplement'
    return f'''<!doctype html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{E(full)}</title>
<meta name="description" content="{E(desc)}">
<meta name="theme-color" content="{ACCENT}">
<link rel="icon" href="favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Instrument+Serif:ital@0;1&amp;family=Inter:wght@400;500;600&amp;display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/style.css">
</head>
<body>
<div class="wrap">
<header class="top">
<a class="logo" href="index.html" aria-label="MBMaths, accueil"><span class="logo-pi" aria-hidden="true">π</span><span class="logo-name">MBMaths</span></a>
<nav class="nav" aria-label="Menu principal">
{links}
</nav>
</header>
<main>
{body}
</main>
<footer class="foot"><span>MBMaths · M. Beaubois</span><span>Lycée Marc Bloch, Sérignan</span></footer>
</div>
<script src="assets/site.js" defer></script>
</body>
</html>
'''


def write(name, content):
    with open(os.path.join(OUT, name), 'w', encoding='utf-8') as f:
        f.write(content)


# ---------- Accueil ----------
def home():
    wave = ' '.join(('M' if i == 0 else 'L') + f'{30 + 5 * i},{110 - 80 * __import__("math").cos(i * 5 * 3.141592653589793 / 100):.1f}' for i in range(91))
    index = [dict(t=f'Chapitre {n} · {TITLES[n - 1]}', s='Seconde · ' + THEMES[n - 1], u=chap_url(n),
                  k=' '.join(d['title'] for d in DATA[n]['cours'] + DATA[n]['exos'] + DATA[n]['plus']) + ' ' + DATA[n]['intro'])
             for n in range(1, READY + 1)]
    index += [dict(t='Seconde · tous les chapitres', s='18 chapitres', u='seconde.html', k=' '.join(TITLES))]
    index += [dict(t=t, s='Glossaire', u='outils.html#glossaire', k=d) for t, d in GLOSSARY]
    index += [dict(t='Calculatrice', s='Boîte à outils', u='outils.html#calculatrice', k='NumWorks Casio tableau de valeurs courbe statistiques'),
              dict(t='Les bases du collège', s='Boîte à outils', u='outils.html#bases', k='fractions priorités puissances développer factoriser équations proportionnalité'),
              dict(t='Spé maths en 1re', s='Boîte à outils', u='outils.html#spe', k='spécialité première orientation')]
    c = CURRENT
    recent = [(f'{TITLES[c - 1].split(",")[0]} · {d["title"]}', chap_url(c)) for d in DATA[c]['cours'][:1] + DATA[c]['exos']]
    recent += [(f'{TITLES[c - 2]} · {d["title"]}', chap_url(c - 1)) for d in DATA[c - 1]['exos'][-1:]]
    rec = '\n'.join(f'<a href="{u}">{ICON_DOC.replace("#16161A", "#5F5F66")}<span>{E(t)}</span><span class="tag">Seconde</span></a>' for t, u in recent)
    tools = [('½', 'Les bases du collège', 'outils.html#bases'), ('Aa', 'Glossaire', 'outils.html#glossaire'),
             ('÷', 'Calculatrice', 'outils.html#calculatrice'), ('∫', 'Spé maths en 1re', 'outils.html#spe')]
    tl = '\n'.join(f'<a class="tool" href="{h}"><span class="glyph" aria-hidden="true">{g}</span><span>{E(l)}</span></a>' for g, l, h in tools)
    body = f'''
<section class="home-hero">
<div>
<p class="kicker">Lycée Marc Bloch · Sérignan · 2026–2027</p>
<h1 class="big">Les maths, <em>simplement.</em></h1>
<p class="lead">Cours, fiches d’exercices et corrigés de M. Beaubois, à télécharger en PDF. Sans compte, sans connexion.</p>
<form class="search" role="search" action="#">
<label>{ICON_SEARCH}<span class="sr">Rechercher</span><input id="recherche" type="search" placeholder="Un chapitre, un mot…" autocomplete="off"></label>
<ul class="results" id="resultats" aria-live="polite"></ul>
</form>
</div>
<div class="anim" aria-hidden="true">
<svg viewBox="0 0 480 220" style="width:100%;height:auto;display:block;overflow:visible">
<defs><clipPath id="clip"><rect x="230" y="0" width="250" height="220"/></clipPath></defs>
<line x1="20" y1="110" x2="200" y2="110" stroke="#E2E1DB"/><line x1="110" y1="20" x2="110" y2="200" stroke="#E2E1DB"/><line x1="230" y1="110" x2="480" y2="110" stroke="#E2E1DB"/>
<circle cx="110" cy="110" r="80" fill="none" stroke="#D6D5CF" stroke-width="1.5"/>
<g class="spin"><line x1="110" y1="110" x2="110" y2="30" stroke="{ACCENT}" stroke-width="1.5" stroke-linecap="round"/><circle cx="110" cy="30" r="6" fill="{ACCENT}"/></g>
<g clip-path="url(#clip)"><g class="wave"><path d="{wave}" fill="none" stroke="{ACCENT}" stroke-width="2" stroke-linecap="round"/></g></g>
<circle class="bob" cx="230" cy="30" r="5" fill="#fff" stroke="{ACCENT}" stroke-width="2"/>
<text x="476" y="212" text-anchor="end" style="font-family:'Instrument Serif',serif;font-style:italic;font-size:20px" fill="#5F5F66">y = cos x</text>
</svg>
</div>
</section>

<section class="section">
<h2 class="kicker" style="display:flex;align-items:center;gap:10px"><span class="dot"></span>Où on en est</h2>
<div class="grid">
<a class="now" href="{chap_url(c)}"><b>2nde 4 · 2nde 9</b><span>{E(TITLES[c - 1])}</span><small>Chapitre {c}</small></a>
</div>
</section>

<section class="section">
<h2 class="kicker">Choisis ta classe</h2>
<div class="levels">
<a class="level" href="seconde.html"><div class="level-top"><span>2nde 4 · 2nde 9</span>{ICON_ARROW}</div><div><span class="level-name">Seconde</span><span class="level-sub">18 chapitres</span></div></a>
<div class="level soon"><div class="level-top"><span>Tle STMG</span><span class="badge" style="color:#6B6B72;background:#EAE9E4">Bientôt</span></div><div><span class="level-name">Terminale STMG</span><span class="level-sub">Page en préparation</span></div></div>
<div class="level soon"><div class="level-top"><span>SNT</span><span class="badge" style="color:#6B6B72;background:#EAE9E4">Bientôt</span></div><div><span class="level-name">SNT</span><span class="level-sub">Page en préparation</span></div></div>
</div>
</section>

<section class="section">
<h2 class="kicker">Boîte à outils</h2>
<div class="grid">
{tl}
</div>
</section>

<section class="section">
<h2 class="kicker">Ajouté récemment</h2>
<div class="list">
{rec}
</div>
</section>
<script type="application/json" id="index-recherche">{json.dumps(index, ensure_ascii=False)}</script>
'''
    write('index.html', page(SITE, 'Cours, exercices et corrigés de maths de M. Beaubois (Lycée Marc Bloch, Sérignan), en PDF, sans compte.', 'accueil', body))


# ---------- Seconde ----------
def seconde():
    chips = '\n'.join(f'<button class="chip" type="button" data-theme="{E(t)}" aria-pressed="{"true" if t == "Tous" else "false"}">{E(t)}</button>' for t in ['Tous', N, F, G, S])
    cards = []
    for i, (t, th) in enumerate(zip(TITLES, THEMES)):
        n = i + 1
        inner = f'<div class="card-top"><span class="num">{n:02d}</span><span class="badge">{"En cours" if n == CURRENT else ("Disponible" if n <= READY else "Bientôt")}</span></div><div><span class="card-title">{E(t)}</span><br><span class="card-theme">{E(th)}</span></div>'
        if n <= READY:
            cards.append(f'<a class="card{" cur" if n == CURRENT else ""}" href="{chap_url(n)}" data-theme="{E(th)}">{inner}</a>')
        else:
            cards.append(f'<div class="card soon" data-theme="{E(th)}">{inner}</div>')
    body = f'''
<section class="hero">
<p class="crumbs"><a href="index.html">Accueil</a> / <span>Seconde</span></p>
<h1 class="h1">Seconde</h1>
<p class="lead">2nde 4 · 2nde 9 : les 18 chapitres de l’année, dans l’ordre. Choisis ton chapitre pour retrouver le cours, les exercices et les corrigés.</p>
</section>
<div class="chips" role="group" aria-label="Filtrer par thème">
{chips}
</div>
<div class="chapters">
{chr(10).join(cards)}
</div>
'''
    write('seconde.html', page('Seconde', 'Les 18 chapitres de Seconde : cours, exercices et corrigés en PDF.', 'seconde', body))


def doc_row(d, kind):
    btns = []
    btns.append(f'<a class="btn" href="{view(d["id"])}" target="_blank" rel="noopener">{"Ouvrir" if kind == "cours" else "Énoncé"}</a>')
    if d['corr']:
        btns.append(f'<a class="btn fill" href="{view(d["corr"])}" target="_blank" rel="noopener">Corrigé</a>')
    btns.append(f'<a class="btn ico" href="{dl(d["id"])}" aria-label="Télécharger {E(d["title"])}" title="Télécharger">{ICON_DL}</a>')
    ico = f'<span class="doc-ico">{ICON_DOC}</span>' if kind == 'cours' else ''
    return f'<div class="doc">{ico}<div class="doc-txt"><b>{E(d["title"])}</b><small>{E(d["sub"])}</small></div><div class="doc-btns">{"".join(btns)}</div></div>'


def chapitre(n):
    d = DATA[n]
    cours = '\n'.join(doc_row(x, 'cours') for x in d['cours'])
    exos = '\n'.join(doc_row(x, 'exos') for x in d['exos']) or '<p class="empty">Les feuilles d’exercices de ce chapitre arrivent bientôt.</p>'
    plus = '\n'.join(f'<a href="{view(x["id"])}" target="_blank" rel="noopener"><b>{E(x["tag"] or "")}</b><span>{E(x["title"])}</span><small>{E(x["sub"])}</small></a>' for x in d['plus'])
    plus = f'<div class="more">{plus}</div>' if plus else '<p class="empty">Les défis de ce chapitre arrivent bientôt.</p>'
    prev = (chap_url(n - 1), '← Chapitre précédent', TITLES[n - 2]) if n > 1 else ('seconde.html', '← Retour', 'Tous les chapitres')
    nxt = (chap_url(n + 1) if n + 1 <= READY else 'seconde.html', 'Chapitre suivant →' if n + 1 <= READY else 'Tous les chapitres →', TITLES[n] if n + 1 <= READY else 'Seconde')
    body = f'''
<section class="hero">
<p class="crumbs"><a href="index.html">Accueil</a> / <a href="seconde.html">Seconde</a> / <span>Chapitre {n}</span></p>
<h1 class="h1 chap">{E(TITLES[n - 1])}</h1>
<p class="lead">{E(d["intro"])}</p>
</section>
<div class="chap-body">
<section class="block" id="cours">
<h2 class="h2">Cours</h2>
{cours}
</section>
<section class="block" id="exercices">
<h2 class="h2">Exercices et corrigés</h2>
{exos}
</section>
<section class="qcm" id="qcm">
<div class="qcm-head"><h2 class="h2">QCM : les bases du chapitre</h2><span class="qcm-score"></span></div>
<div class="bar"><div></div></div>
<div class="qcm-zone"><noscript>Active JavaScript pour faire le QCM.</noscript></div>
</section>
<section class="block" id="plus">
<h2 class="h2">Pour aller plus loin</h2>
{plus}
</section>
<p class="note">{ICON_INFO}Les évaluations et leurs corrigés sont ajoutés après le contrôle.</p>
</div>
<nav class="pager" aria-label="Chapitres">
<a href="{prev[0]}"><small>{prev[1]}</small><span>{E(prev[2])}</span></a>
<a class="next" href="{nxt[0]}"><small>{nxt[1]}</small><span>{E(nxt[2])}</span></a>
</nav>
<script type="application/json" id="qcm-data">{json.dumps(QUIZ[n], ensure_ascii=False)}</script>
'''
    write(chap_url(n), page(f'Chapitre {n} · {TITLES[n - 1]}', f'Seconde, chapitre {n} : {TITLES[n - 1]}. Cours, exercices, corrigés et QCM.', 'seconde', body))


def outils():
    bases = ['Fractions', 'Priorités opératoires', 'Puissances', 'Développer et factoriser', 'Équations simples', 'Proportionnalité']
    bl = '\n'.join(f'<div class="base"><b>{E(b)}</b><small>Fiche et exercices bientôt en ligne</small></div>' for b in bases)
    words = '\n'.join(f'<div class="word"><dt>{E(t)}</dt><dd>{E(d)}</dd></div>' for t, d in GLOSSARY)
    calcs = [('NumWorks', [('Tableau de valeurs', 'Application Fonctions → saisir f(x) → onglet Tableau.'), ('Tracer une courbe', 'Application Fonctions → saisir f(x) → onglet Graphique.'), ('Statistiques', 'Application Statistiques → saisir valeurs et effectifs → onglet Stats.')]),
             ('Casio Graph 90+E', [('Tableau de valeurs', 'MENU → Table → saisir Y1 → F6 (TABLE).'), ('Tracer une courbe', 'MENU → Graphe → saisir Y1 → F6 (DRAW).'), ('Statistiques', 'MENU → Statistique → listes → F2 (CALC) → F1 (1-VAR).')])]
    cl = '\n'.join(f'<div class="calc"><h3>{E(nm)}</h3>' + ''.join(f'<div><b>{E(a)}</b><span>{E(b)}</span></div>' for a, b in it) + '</div>' for nm, it in calcs)
    spe = ['Second degré', 'Suites', 'Dérivation', 'Fonction exponentielle', 'Trigonométrie', 'Produit scalaire', 'Probabilités conditionnelles', 'Variables aléatoires']
    sl = ' '.join(f'<span class="pill">{E(s)}</span>' for s in spe)
    tabs = [('bases', 'Les bases du collège'), ('glossaire', 'Glossaire'), ('calculatrice', 'Calculatrice'), ('spe', 'Spé maths en 1re')]
    tb = '\n'.join(f'<button type="button" role="tab" id="tab-{i}" aria-controls="{i}" aria-selected="{"true" if k == 0 else "false"}">{E(l)}</button>' for k, (i, l) in enumerate(tabs))
    body = f'''
<section class="hero">
<p class="crumbs"><a href="index.html">Accueil</a> / <span>Boîte à outils</span></p>
<h1 class="h1">Boîte à outils</h1>
<p class="lead">Tout ce qui sert dans tous les chapitres : revoir les bases, comprendre un mot, utiliser sa calculatrice, préparer la 1re.</p>
</section>
<div class="tabs" role="tablist">
{tb}
</div>
<div class="panel" id="bases" role="tabpanel" aria-labelledby="tab-bases">
<p class="lead" style="font-size:16px;margin-bottom:16px">Les notions du collège dont on se sert tout le temps en Seconde.</p>
<div class="grid">
{bl}
</div>
</div>
<div class="panel" id="glossaire" role="tabpanel" aria-labelledby="tab-glossaire" hidden>
<label class="gloss-search">{ICON_SEARCH}<span class="sr">Chercher un mot</span><input id="glossaire-recherche" type="search" placeholder="Chercher un mot : antécédent, médiane…" autocomplete="off"></label>
<dl style="margin:8px 0 0">
{words}
</dl>
<p id="glossaire-vide" style="color:var(--muted)" hidden>Aucun mot trouvé. Demande-le en classe, on l’ajoutera !</p>
</div>
<div class="panel" id="calculatrice" role="tabpanel" aria-labelledby="tab-calculatrice" hidden>
<div class="calcs">
{cl}
</div>
</div>
<div class="panel" id="spe" role="tabpanel" aria-labelledby="tab-spe" hidden>
<div class="spe">
<div><h2 class="h2" style="font-size:34px">La spécialité maths en 1re</h2>
<p style="margin:0;color:#3A3A40">4 heures par semaine. On y prolonge le travail de Seconde, avec davantage de calcul et de démonstrations. Au programme :</p>
<div style="display:flex;flex-wrap:wrap;gap:8px">{sl}</div></div>
<div class="box"><span class="kicker" style="color:var(--accent);font-size:13px;font-weight:600">Pour bien s’y préparer</span>
<span>• Être à l’aise avec le calcul littéral et les fractions.</span>
<span>• Bien maîtriser les fonctions (lecture graphique, variations).</span>
<span>• Travailler le livret « Objectif 1re spé » en autonomie.</span>
<span>• En parler en classe : on peut faire le point ensemble.</span></div>
</div>
</div>
'''
    write('outils.html', page('Boîte à outils', 'Bases du collège, glossaire, calculatrice et spé maths en 1re.', 'outils', body))


def notfound():
    body = '''
<section class="hero">
<h1 class="h1">Page introuvable</h1>
<p class="lead">Cette page n’existe pas ou a changé d’adresse.</p>
<p><a class="btn fill" href="index.html">Retour à l’accueil</a></p>
</section>
'''
    write('404.html', page('Page introuvable', 'Page introuvable', '', body))


os.makedirs(OUT, exist_ok=True)
home(); seconde(); outils(); notfound()
for n in range(1, READY + 1):
    chapitre(n)
write('favicon.svg', f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="16" fill="{ACCENT}"/><text x="32" y="46" text-anchor="middle" font-family="Georgia,serif" font-size="42" fill="#fff">π</text></svg>\n')
write('.nojekyll', '')
print('ok')
