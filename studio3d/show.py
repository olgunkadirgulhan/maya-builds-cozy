"""Animal shadows in 3D: an owl teacher asks a curious frog in the forest, the shadow turns into the animal."""
import random, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import core, quiz


def render(p, mp4, shadow):
    if not core.on(p['n']): return None
    rnd = random.Random(p['seed']); qs = p['qs']; th = dict(bar='#1c5b3a', hink='#fff3c4', bg='#f6f1dc', ok='#2f8f4e', dim='#e2dbbd', ink='#1d2b1c')
    def mk(q, i):
        b, a = shadow(q['emoji'], 700)
        return lambda s: core.card(f'SHADOW {i + 1} OF {len(qs)}', b if s == 'ok' else a, q['opts'], q['name'], s, th)
    R = [dict(card=mk(q, i), a=q['name'], wrong=next(c for c in q['opts'] if c != q['name'])) for i, q in enumerate(qs)]
    hook = rnd.choice(['Whose shadow is that? Do not blink.', 'Something is hiding in the forest.', 'Six shadows. Can you name them all?'])
    ep = quiz.episode(Path(mp4).with_suffix(''), R, 32, 33, rnd.choice([['orman'], ['kir', 'orman'], ['park', 'orman'], ['magara', 'orman']]), hook, 'Which animal is this?', 'How many shadows did you get? Tell me!', rnd, 'yumusak')
    return core.make(ep, mp4)
