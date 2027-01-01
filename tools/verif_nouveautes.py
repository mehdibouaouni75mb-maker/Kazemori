# Vérifie que la version du jeu (BUILD_TAG de game.html) a son entrée FR + EN dans nouveautes.json,
# lu par la page publique https://mehdibouaouni75mb-maker.github.io/nouveautes/
# Version sans rien de visible pour les joueurs : {"versions": ["v200"], "interne": true}
import json, os, re, sys
racine = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
tag = re.search(r"BUILD_TAG = '([^']+)'", open(os.path.join(racine, 'game.html'), encoding='utf-8').read()).group(1)
liste = json.load(open(os.path.join(racine, 'nouveautes.json'), encoding='utf-8'))
erreurs = []
for x in liste:
    nom = '/'.join(x.get('versions') or ['?'])
    if not x.get('versions'): erreurs.append(f'{nom} : "versions" manque')
    if x.get('interne'): continue
    if not re.fullmatch(r'\d{4}-\d\d-\d\d', x.get('date', '')): erreurs.append(f'{nom} : date AAAA-MM-JJ attendue')
    if not x.get('points'): erreurs.append(f'{nom} : "points" est vide')
    for t in [x.get('titre', {})] + x.get('points', []):
        if not (t.get('fr') and t.get('en')): erreurs.append(f'{nom} : un texte n’a pas ses deux langues')
    for p in x.get('points', []):
        if p.get('type') not in ('nouveau', 'equilibrage', 'correction'): erreurs.append(f'{nom} : type inconnu {p.get("type")!r}')
    if 'kurogane' in json.dumps(x, ensure_ascii=False).lower(): erreurs.append(f'{nom} : spoiler (Kurogane)')
if not any(tag in x.get('versions', []) for x in liste): erreurs.append(f'{tag} n’a pas d’entrée dans nouveautes.json')
print('\n'.join(erreurs) or f'nouveautes.json : {tag} est annoncée, tout est en ordre')
sys.exit(bool(erreurs))
