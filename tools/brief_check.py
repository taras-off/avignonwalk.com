"""Checks content/ against the Master Editorial Brief. Usage: python3 tools/brief_check.py [lang ...]"""
import re, sys, glob, os
FAQ = r'^## (FAQ|Questions fréquentes|Preguntas frecuentes|Häufige Fragen|Domande frequenti|Вопросы и ответы)\s*$'
BAD = r'hidden gem|must-see|must see|breathtaking|rich history|iconic|vibrant|ultimate guide|something for everyone'
TIPS = r'^## .*(tips|conseils|consejos|Tipps|consigli|совет)'
MIST = r'^## .*(Mistakes|erreurs|Errores|Fehler|Errori|ошибок)'
def words(s): return len(re.findall(r"[^\W_]+(?:[’'.,-][^\W_]+)*", re.sub(r'\]\([^)]*\)', ']', s)))
for lang in sys.argv[1:] or ['en', 'fr', 'es', 'de', 'it', 'ru']:
    for f in sorted(glob.glob(f'content/{lang}/*.md')):
        b = open(f, encoding='utf-8').read().split('---\n', 2)[2]
        n = words(b); lead = b.split('\n---\n')[0]
        q = re.search(r'\*\*[^*]+:\*\*(.*)', lead); intro = lead[q.end():]
        parts = re.split(r'(?m)^(?=## )', b); sec = lambda p: next((x for x in parts if re.search(p, x, re.M | re.I)), '')
        tips, mist, faq = sec(TIPS), sec(MIST), sec(FAQ)
        gap, run = 0, 0
        for block in re.split(r'\n\s*\n', b):
            if re.match(r'\s*(\||>|[-*] |\d+\. )', block): run = 0
            elif not block.startswith('#'): run += words(block); gap = max(gap, run)
        print(f"{lang}/{os.path.basename(f)[:20]:20} words {n:5} quick {words(q.group(1)):3} intro {words(intro):3} tables {len(re.findall(r'(?m)^\|[-| :]+\|$', b))} "
              f"tips {len(re.findall(r'(?m)^(?:\d+\.|-) ', tips)):2} mistakes {len(re.findall(r'(?m)^- ', mist))} faq {len(re.findall(r'(?m)^\*\*.+\?\*\*', faq))} "
              f"concl {'Y' if ('01-' in f or not re.search(FAQ, parts[-2], re.M)) else '-'} ext {len(re.findall(r'\]\(https?://', b))} int {len(re.findall(r'\]\(/', b))} guide {b.count('(#audio)')} maxprose {gap} {re.findall(BAD, b, re.I) or ''}")
