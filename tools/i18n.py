#!/usr/bin/env python3
"""أداة ترجمة حارس الرمال.
تستخرج كل النصوص العربية من index.html وتترجم الناقص منها لكل لغة عبر Claude API،
وتكتب النتيجة في i18n/<lang>.json. تشتغل من GitHub Actions (المفتاح في السر ANTHROPIC_API_KEY).
الاستخدام: python3 tools/i18n.py [--langs es,fr] [--max 4000] [--dry]
"""
import json, os, re, sys, time, threading, urllib.request, urllib.error
from concurrent.futures import ThreadPoolExecutor

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, 'index.html')
OUT = os.path.join(ROOT, 'i18n')
MODEL = os.environ.get('I18N_MODEL', 'claude-sonnet-5-5')
BATCH = 70

# code: (الاسم بلغته, الاسم بالإنجليزي للبرومبت, الاتجاه, كود النطق)
LANGS = {
    'en': ('English', 'English', 'ltr', 'en-US'),
    'es': ('Español', 'Spanish (Latin America, neutral)', 'ltr', 'es-MX'),
    'pt': ('Português', 'Portuguese (Brazil)', 'ltr', 'pt-BR'),
    'fr': ('Français', 'French', 'ltr', 'fr-FR'),
    'de': ('Deutsch', 'German', 'ltr', 'de-DE'),
    'tr': ('Türkçe', 'Turkish', 'ltr', 'tr-TR'),
    'ru': ('Русский', 'Russian', 'ltr', 'ru-RU'),
    'id': ('Bahasa Indonesia', 'Indonesian', 'ltr', 'id-ID'),
    'hi': ('हिन्दी', 'Hindi', 'ltr', 'hi-IN'),
    'ur': ('اردو', 'Urdu', 'rtl', 'ur-PK'),
    'zh': ('简体中文', 'Chinese (Simplified)', 'ltr', 'zh-CN'),
    'ja': ('日本語', 'Japanese', 'ltr', 'ja-JP'),
    'ko': ('한국어', 'Korean', 'ltr', 'ko-KR'),
}

AR_RUN = re.compile(r'[؀-ۿ](?:[؀-ۿً-ٰٟـ،؛؟]|[ ](?=[؀-ۿ]))*')


def load_source():
    s = open(SRC, encoding='utf-8').read()
    i = s.index('const TRD={'); j = s.index('\n', i)
    trd = json.loads(s[i + 10:j].rstrip().rstrip(';'))
    k = s.index('Object.assign(TRD,', j); k2 = s.index('});', k)
    trd.update(json.loads(s[k + 18:k2 + 1]))
    body = s[:i] + s[k2:]
    body = re.sub(r'/\*.*?\*/', '', body, flags=re.S)
    keys = dict.fromkeys(trd)            # يحافظ على الترتيب
    for m in AR_RUN.finditer(body):
        r = m.group(0).strip()
        if r and not re.fullmatch(r'[٠-٩،؛؟ ]+', r):
            keys.setdefault(r)
    return list(keys), trd


def covered_en(run, d):
    """نفس منطق trRun في اللعبة: هل القاموس الإنجليزي يغطي النص كامل؟"""
    if run in d: return True
    w = run.split(' '); i = 0
    while i < len(w):
        hit = False
        for j in range(len(w), i, -1):
            k = ' '.join(w[i:j])
            if k in d or (re.match(r'^و[؀-ۿ]{2}', k) and k[1:] in d):
                hit = True; i = j; break
        if not hit:
            wc = re.sub(r'[،؛؟]+$', '', w[i])
            if wc not in d: return False
            i += 1
    return True


SYSTEM = """You are localizing a mobile survival game called "حارس الرمال" (Sand Guardian), set in Oman and the Gulf. The source strings are Arabic in casual Gulf dialect. Translate them into {lang} for the game's UI.

Rules:
- Natural, short, game-UI style in {lang}. Buttons and labels must stay compact.
- Many strings are FRAGMENTS that the game joins with numbers or names at runtime (for example a lone word like "من" between two numbers, "عدو" after a number, or a phrase that ends mid-sentence). Translate each fragment so it still reads correctly when a number or name sits before or after it. Never add words that are not in the source, never add a trailing period.
- Keep punctuation, emoji, symbols and Latin words (VIP, XP) as they are. Use Western digits.
- Place names (نزوى، صور، الباطنة، الشرقية، الهوتة، عُمان) are transliterated or use the common exonym in {lang}. The game title is translated as the local equivalent of "Sand Guardian".
- When an English reference is given, it shows the intended meaning; follow it.
- Output ONLY a JSON array of strings, exactly one translation per input item, same order, no comments."""


def call(lang_name, items, key):
    user = 'Translate these %d items. Each item is {"ar": source, "en": optional reference}.\n' % len(items) + json.dumps(items, ensure_ascii=False)
    body = json.dumps({
        'model': MODEL, 'max_tokens': 8000,
        'system': SYSTEM.replace('{lang}', lang_name),
        'messages': [{'role': 'user', 'content': user}],
    }).encode()
    req = urllib.request.Request('https://api.anthropic.com/v1/messages', data=body, headers={
        'x-api-key': key, 'anthropic-version': '2023-06-01', 'content-type': 'application/json'})
    for attempt in range(8):
        try:
            with urllib.request.urlopen(req, timeout=180) as r:
                d = json.load(r)
            txt = ''.join(c.get('text', '') for c in d.get('content', []) if c.get('type') == 'text')
            a = txt[txt.index('['):txt.rindex(']') + 1]
            return json.loads(a), d.get('usage', {})
        except urllib.error.HTTPError as e:
            msg = e.read().decode('utf-8', 'replace')[:300]
            print('  HTTP', e.code, msg, flush=True)
            if e.code in (400, 401, 403, 404): raise SystemExit('API refused the request: ' + msg)
            time.sleep(20 if e.code in (429, 529) else 8 * (attempt + 1))
        except Exception as e:
            print('  retry:', type(e).__name__, str(e)[:120], flush=True)
            time.sleep(5 * (attempt + 1))
    return None, {}


def main():
    args = sys.argv[1:]
    def opt(n, dv=None):
        return args[args.index(n) + 1] if n in args else dv
    dry = '--dry' in args
    want = [x for x in (opt('--langs') or ','.join(LANGS)).split(',') if x in LANGS]
    budget = int(opt('--max', '100000'))
    keys, trd = load_source()
    os.makedirs(OUT, exist_ok=True)
    key = os.environ.get('ANTHROPIC_API_KEY', '')
    if not key and not dry: raise SystemExit('ANTHROPIC_API_KEY is missing')
    tot = {'in': 0, 'out': 0}; report = {}; lock = threading.Lock(); jobs = []
    for lg in want:
        path = os.path.join(OUT, lg + '.json')
        cur = json.load(open(path, encoding='utf-8')) if os.path.exists(path) else {}
        if lg == 'en':
            need = [k for k in keys if k not in cur and not covered_en(k, trd)]
        else:
            need = [k for k in keys if k not in cur]
        need = need[:max(0, budget)]; budget -= len(need)
        print('%s: %d strings, %d already done, %d to translate' % (lg, len(keys), len(cur), len(need)), flush=True)
        report[lg] = len(need)
        if need and not dry: jobs.append((lg, path, cur, need))

    def work(job):
        lg, path, cur, need = job
        for b in range(0, len(need), BATCH):
            part = need[b:b + BATCH]
            items = [({'ar': k, 'en': trd[k]} if k in trd and lg != 'en' else {'ar': k}) for k in part]
            res, us = call(LANGS[lg][1], items, key)
            with lock:
                tot['in'] += us.get('input_tokens', 0); tot['out'] += us.get('output_tokens', 0)
            if not res or len(res) != len(part):
                print('  %s batch %d skipped (bad reply), will retry next run' % (lg, b // BATCH), flush=True)
                continue
            for k, v in zip(part, res):
                if isinstance(v, str) and v.strip():
                    v = v.strip()
                    if LANGS[lg][2] == 'ltr': v = v.replace('٪', '%').replace('،', ',').replace('؛', ';').replace('؟', '?')
                    cur[k] = v
            json.dump(cur, open(path, 'w', encoding='utf-8'), ensure_ascii=False, indent=0, sort_keys=True)
            print('  %s %d/%d' % (lg, min(b + BATCH, len(need)), len(need)), flush=True)

    with ThreadPoolExecutor(max_workers=int(os.environ.get('I18N_WORKERS', '4'))) as ex:
        list(ex.map(work, jobs))
    tin, tout = tot['in'], tot['out']
    man = {c: {'name': v[0], 'dir': v[2], 'tts': v[3],
               'n': (len(json.load(open(os.path.join(OUT, c + '.json'), encoding='utf-8'))) if os.path.exists(os.path.join(OUT, c + '.json')) else 0)}
           for c, v in LANGS.items()}
    json.dump(man, open(os.path.join(OUT, 'langs.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print('TOTAL tokens in=%d out=%d' % (tin, tout), 'translated:', report, flush=True)


if __name__ == '__main__':
    main()
