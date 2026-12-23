"""One-off: turns the guide's own photos into the site's webp set. Usage: python3 tools/images.py <folder with source jpgs>"""
import sys, os
from PIL import Image
S = sys.argv[1]; D = os.path.join(os.path.dirname(__file__), '..', 'public', 'img')
M = {'promo_6': 'palace-from-rhone', 'promo_9': 'bridge-reflection', 'promo_8': 'palace-towers', 'promo_2': 'palace-square', 'promo_3': 'square-painter',
     'promo_4': 'ramparts-lawn', 'promo_5': 'st-martial-church', 'promo_7': 'ramparts-planes', 'promo_10': 'cathedral', 'promo_11': 'golden-virgin', 'promo_13': 'carousel-opera',
     'promo_14': 'clock-tower-angel', 'promo_15': 'teinturiers-wheel', 'promo_17': 'palace-artichokes', 'promo_18': 'olives', 'frame': 'app-palace',
     'p1': 'rampart-tower', 'p2': 'lapidaire', 'p5': 'corner-madonna', 'p9_2': 'tarasque-bench', 'p10': 'water-wheel', 'p13_1': 'les-halles', 'p14': 'saint-jean-tower', 'p16_1': 'saint-pierre',
     'p17_1': 'clock-tower', 'p19': 'palace-entrance', 'p21': 'doms-garden', 'p22': 'bridge-chapel'}
for k, n in M.items():
    im = Image.open(os.path.join(S, k + '.jpg')).convert('RGB')
    tall = im.height > im.width          # portrait stop photos are shown at most 340 px wide
    for w in (480,) if tall else ((768, 1600) if k == 'promo_6' else ()) + (800, 1024):
        im.resize((w, round(im.height * w / im.width)), Image.LANCZOS).save(os.path.join(D, f'{n}-{w}.webp'), quality=62 if w == 1600 else 72, method=6)
