"""Does the pack lead its reader to an action? For every topic and every kind of pack.
Run it 2 times: with the plan before anything is drawn, and with the words of the finished slides.
use:     who, action, answer, needs (what the reader must bring: a figure, an approval, a person, a date),
         first_said and handed_over: (slide number, words that stand on that slide)
section: name, question, before, after (what the reader thinks or does), action, slides (list of numbers)
page:    n, topic, text, kind ('summary', 'break', 'conclusion' or 'content'). Pages without a kind are content.
It cannot judge whether an action is the right one. The reader who attacks the thinking does that."""
import re
NO_ACTION = ('understand', 'know', 'learn', 'see', 'be aware', 'be informed', 'get an overview', 'read')
flat = lambda t: re.sub(r'\s+', ' ', str(t).replace('’', "'")).casefold()

def check_use(uses, sections, pages):
    out, T, small = [], {p['n']: flat(p.get('text', '')) for p in pages}, len(pages) < 6
    if not uses: return ['no use is named: nobody acts on this pack']
    for u in uses:
        a = str(u.get('action', '')).strip(); name = a or '?'
        for k in ('who', 'action', 'answer') + (() if small else ('needs',)):
            if not str(u.get(k, '')).strip(): out.append(f"use '{name}': '{k}' is empty")
        if a.casefold().startswith(NO_ACTION): out.append(f"use '{name}': this is no action. What does the reader do afterwards?")
        if small: continue                                        # on 1 to 5 slides the use shapes the conclusion and is not printed
        for k, ok, where in (('first_said', lambda n: n <= 4, 'on the first 4 slides'), ('handed_over', lambda n: n >= max(T) - 2, 'on the last 3 slides')):
            if not u.get(k): out.append(f"use '{name}': it does not stand {where}"); continue
            n, words = u[k]
            if not ok(n): out.append(f"use '{name}': slide {n} is not {where}")
            if flat(words) not in T.get(n, ''): out.append(f"use '{name}': '{words}' does not stand on slide {n}")
    if small: return out
    if not 2 <= len(sections) <= 6: out.append(f'{len(sections)} sections. Use 3 to 5, 1 for each question of the reader')
    acts, home = [u.get('action') for u in uses], {}
    for s in sections:
        for k in ('question', 'before', 'after'):
            if not str(s.get(k, '')).strip(): out.append(f"section '{s['name']}': '{k}' is empty")
        if s.get('before') and flat(s['before']) == flat(s.get('after')): out.append(f"section '{s['name']}': the reader thinks the same as before, so cut it")
        if s.get('action') not in acts: out.append(f"section '{s['name']}': it leads to no action")
        for n in s['slides']: home[n] = s['name']
    body = [p for p in pages if p.get('kind', 'content') == 'content']
    for p in body:
        if p['n'] not in home: out.append(f"slide {p['n']} {p['topic']}: it answers no question of the reader")
    run = [home[p['n']] for p in body if p['n'] in home]; run = [x for i, x in enumerate(run) if i == 0 or x != run[i-1]]
    for x in dict.fromkeys(run):
        if run.count(x) > 1: out.append(f"section '{x}': it stops and comes back later, so the flow breaks")
    n = sum(p.get('kind') in ('break', 'conclusion') for p in pages)
    if n > len(pages) / 4: out.append(f'{n} of {len(pages)} slides are section breaks and conclusion pages, at most 1 in 4')
    return out
