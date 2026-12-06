"""Builds privacy.html (all languages) from texts_*.py and the game's menu labels.
Usage: python3 tools/build.py <path to the game's i18n folder>"""
import html, json, sys, os
sys.path.insert(0, os.path.dirname(__file__))
from texts_a import T as A
from texts_b import T as B
from texts_c import T as C
from texts_pgs import P
T = {**A, **B, **C}
for _l, (_h, _p, _d) in P.items():
    T[_l].update(h_pgs=_h, pgs=_p, date=_d)
from texts_cloud import C
for _l, (_old, _new, _h2, _del, _hp, _cloud) in C.items():
    assert _old in T[_l]["summary"], _l
    T[_l].update(summary=T[_l]["summary"].replace(_old, _new), h2=_h2, deleted=_del, h_pgs=_hp, cloud=_cloud)
from texts_version import V
for _l, (_hv, _v) in V.items():
    T[_l].update(h_version=_hv, version=_v)
from texts_features import F, DATE
for _l, (_hf, _f) in F.items():
    T[_l].update(h_features=_hf, features=_f, date=DATE[_l])
from texts_server import S, DATE as DATE2
SERVER = {}
for _l, (_hs, _ps) in S.items():
    T[_l].update(h_server=_hs, date=DATE2[_l])
    SERVER[_l] = _ps
ORDER = ["fr","en","es","pt_BR","de","it","ru","tr","pl","id","vi","th","hi","ar","ja","ko","zh_CN","zh_TW"]
HTML_LANG = {"pt_BR":"pt-BR","zh_CN":"zh-Hans","zh_TW":"zh-Hant"}
i18n = sys.argv[1]
def label(lang, key):
    if lang == "fr":
        return {"PARAMÈTRES":"Paramètres"}.get(key, key)
    v = json.load(open(os.path.join(i18n, lang + ".json"), encoding="utf-8")).get(key, key)
    return v.capitalize() if key == "PARAMÈTRES" and v.isupper() else v
LINKS = '<a href="https://policies.google.com/privacy">policies.google.com/privacy</a> · <a href="https://policies.google.com/technologies/ads">policies.google.com/technologies/ads</a>'
MAIL = '<a href="mailto:NAUNAU_DEV@proton.me">NAUNAU_DEV@proton.me</a>'
def sec(lang):
    t = {k: html.escape(v) for k, v in T[lang].items()}
    lab = {"settings": html.escape(label(lang, "PARAMÈTRES")), "privacy": html.escape(label(lang, "Confidentialité et publicité"))}
    rtl = ' dir="rtl"' if lang == "ar" else ""
    h = [f'<section id="{lang}" lang="{HTML_LANG.get(lang, lang)}"{rtl}>', f'<h1>{t["title"]}</h1>', f'<p class="date">{t["date"]}</p>',
         f'<p>{t["publisher"]} {MAIL}</p>']
    if t["note"]:
        h.append(f'<p class="note">{t["note"]}</p>')
    h += [f'<h2>{t["h1"]}</h2>', f'<p>{t["summary"]}</p>',
          f'<h2>{t["h2"]}</h2>', f'<ul><li>{t["li_progress"]}</li><li>{t["li_settings"]}</li><li>{t["li_stats"]}</li></ul>', f'<p>{t["deleted"]}</p>',
          f'<h2>{t["h3"]}</h2>', f'<p>{t["ads_intro"]}</p>', f'<ul><li>{t["li_adid"]}</li><li>{t["li_ip"]}</li><li>{t["li_loc"]}</li></ul>',
          f'<p>{t["google"]} {LINKS}</p>', f'<p>{t["consent"].format(**lab)}</p>', f'<p>{t["adid"]}</p>', f'<p>{t["rewarded"]}</p>',
          f'<h2>{t["h4"]}</h2>', f'<p>{t["purchases"]}</p>', f'<p>{t["noads"]}</p>',
          f'<h2>{t["h_pgs"]}</h2>', f'<p>{t["pgs"]}</p>', f'<p>{t["cloud"]}</p>',
          f'<h2>{t["h_version"]}</h2>', f'<p>{t["version"]}</p>',
          f'<h2>{t["h_features"]}</h2>', f'<p>{t["features"]}</p>',
          f'<h2>{t["h_server"]}</h2>', *[f'<p>{html.escape(x)}</p>' for x in SERVER[lang]],
          f'<h2>{t["h5"]}</h2>', f'<p>{t["children"]}</p>',
          f'<h2>{t["h6"]}</h2>', f'<p>{t["rights"]} {MAIL}</p>',
          f'<h2>{t["h7"]}</h2>', f'<p>{t["changes"]}</p>', '</section>']
    return "\n".join(h)
nav = "".join(f'<a href="#{l}" lang="{HTML_LANG.get(l, l)}">{html.escape(T[l]["name"])}</a>' for l in ORDER)
page = f'''<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Bascule – Confidentialité / Privacy</title>
<style>
  :root {{ color-scheme: light dark; --bg:#fbfaf8; --fg:#1d1b18; --muted:#6b665f; --line:#e4e0d9; --accent:#6a3fd1; }}
  @media (prefers-color-scheme: dark) {{ :root {{ --bg:#0b0b0d; --fg:#f2efe9; --muted:#8e8a84; --line:#2a2a2f; --accent:#b49bff; }} }}
  body {{ margin:0; background:var(--bg); color:var(--fg); font:16px/1.6 system-ui, -apple-system, "Segoe UI", Roboto, "Noto Sans", sans-serif; }}
  main {{ max-width:720px; margin:0 auto; padding:32px 20px 64px; }}
  nav {{ display:flex; flex-wrap:wrap; gap:8px 16px; margin-bottom:24px; font-size:14px; }}
  a {{ color:var(--accent); overflow-wrap:anywhere; }}
  h1 {{ font-size:26px; font-weight:600; margin:0 0 4px; }}
  h2 {{ font-size:17px; margin:28px 0 6px; }}
  p {{ margin:0 0 10px; }}
  ul {{ margin:0 0 10px; padding-inline-start:22px; }}
  .date, .note {{ color:var(--muted); font-size:14px; }}
  section + section {{ margin-top:56px; padding-top:32px; border-top:1px solid var(--line); }}
</style>
</head>
<body>
<main>
<nav>{nav}</nav>
{chr(10).join(sec(l) for l in ORDER)}
</main>
</body>
</html>
'''
open(os.path.join(os.path.dirname(__file__), "..", "privacy.html"), "w", encoding="utf-8").write(page)
missing = [(l, k) for l in ORDER for k in T["fr"] if k not in T[l]]
print("languages:", len(ORDER), "missing keys:", missing)
