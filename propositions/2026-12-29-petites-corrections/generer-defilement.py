#!/usr/bin/env python3
"""Proposition du 30/12, version 3 : tout le formulaire défile, « Envoyer » est à la fin. À passer après aide.py (session de l'architecture).
Modifie une copie : python3 -I generer-defilement.py <dossier-des-planches-copiées>"""
import glob, os, sys
A = '<div style="flex: 1 0 300px; min-height: 0; overflow-y: auto; display: flex; flex-direction: column">'; n = 0
for f in sorted(glob.glob(sys.argv[1] + '/E4-Signalement*.dc.html') + glob.glob(sys.argv[1] + '/E6-Ecrire*.dc.html')):
    s = open(f, encoding='utf-8', newline='').read(); assert s.count(A) == 1, os.path.basename(f)
    open(f, 'w', encoding='utf-8', newline='').write(s.replace(A, A.replace('flex: 1 0 300px; min-height: 0; overflow-y: auto;', 'flex: 1 0 auto;'))); n += 1
print(n, 'planches')
