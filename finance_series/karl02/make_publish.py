"""Collects everything the user needs to publish Karl #02 by hand into PUBLISH/. python3 make_publish.py"""
import os, shutil, json
os.chdir(os.path.dirname(os.path.abspath(__file__))); P = 'PUBLISH'
for d in ['', '07_SUBTITLES', '08_AUDIO_TRACKS', '10_SHORTS']: os.makedirs(os.path.join(P, d), exist_ok=True)
ns = {'__file__': os.path.abspath('package.py')}; exec(open('package.py').read().split('md = f"""')[0], ns)
DESC = ns['DESC'].replace('->', '→'); LANG = ns['LANG']
assert '<' not in DESC and '>' not in DESC
def w(name, txt): open(os.path.join(P, name), 'w', encoding='utf-8').write(txt.strip() + '\n')
shutil.copy('KARL02_Pay_In_4_Real_Price.mp4', f'{P}/01_VIDEO_KARL02_Pay_In_4.mp4')
for L in 'ABC': shutil.copy(f'thumb_{L}.jpg', f'{P}/02_THUMB_{L}.jpg')
w('03_TITLE.txt', 'What If Every "Pay in 4" Button Showed the Real Price?\n\nA/B variants (if Studio offers title tests):\nWhat If You Could See the Real Price of Everything?\nWhat If "Pay in 4" Told You the Truth?')
w('04_DESCRIPTION.txt', DESC)
tags = "what if, what if you, buy now pay later, BNPL, pay in 4, black friday, cyber monday, real price, credit card debt, minimum payment, credit card interest, personal finance, money, budgeting, animation, story, the other timeline, karl"
assert len(tags) <= 500; w('05_TAGS.txt', tags)
w('06_FIRST_COMMENT.txt', 'If every "Pay in 4" button showed you the real price... what\'s the FIRST thing you\'d look at? 👇')
TM = json.load(open('build/ep_timing.json')); spans = TM['lines']
def t(x): ms = int(round(x * 1000)); return f"{ms // 3600000:02d}:{ms // 60000 % 60:02d}:{ms // 1000 % 60:02d},{ms % 1000:03d}"
shutil.copy('captions_en.srt', f'{P}/07_SUBTITLES/captions_en.srt')
for lang in ['es', 'pt-BR', 'de', 'fr', 'uk']:
    lines = open(f'dub/{lang}.txt', encoding='utf-8').read().strip().split('\n'); assert len(lines) == len(spans)
    with open(f'{P}/07_SUBTITLES/captions_{lang}.srt', 'w', encoding='utf-8') as f:
        for i, ((a, b), l) in enumerate(zip(spans, lines)):
            nxt = spans[i + 1][0] if i + 1 < len(spans) else b + 1.5
            f.write(f"{i + 1}\n{t(a)} --> {t(max(b + 0.1, min(nxt - 0.05, b + 1.0)))}\n{l}\n\n")
    shutil.copy(f'audio/{lang}.m4a', f'{P}/08_AUDIO_TRACKS/{lang}.m4a')
names = {'es': 'Spanish (Español)', 'pt-BR': 'Portuguese, Brazil (Português)', 'de': 'German (Deutsch)', 'fr': 'French (Français)', 'uk': 'Ukrainian (Українська)'}
w('09_TRANSLATIONS_titles_descriptions.txt', '\n\n'.join(f"=== {names[k]} ===\nTITLE: {tt}\nDESCRIPTION:\n{dd}" for k, (tt, dd) in LANG.items()))
q = json.load(open('../SHORTS_QUEUE.json')); sh = [x for x in q if x['ep'] == 'karl02']
for n, (x, f) in enumerate(zip(sh, ['short1_button_told_the_truth.mp4', 'short2_minus40_cost_more.mp4']), 1):
    shutil.copy(f, f'{P}/10_SHORTS/SHORT{n}_{f}')
    w(f'10_SHORTS/SHORT{n}_TITLE_DESCRIPTION_TAGS.txt', f"TITLE:\n{x['title']}\n\nDESCRIPTION:\n{x['description'].replace('->', '→')}\nFull video: PASTE_LINK_TO_THE_LONG_VIDEO\n\nTAGS:\n{', '.join(x['tags'])}")
print('ok')
