"""Builds ../index.html from content.py, page.css, page.js and shell.html (the live site's header, footer and styles).
Run: python src/build.py"""
import base64, re, sys
from pathlib import Path
SRC = Path(__file__).resolve().parent; ROOT = SRC.parent
sys.path.insert(0, str(SRC)); sys.dont_write_bytecode = True
import content as C
HERO_IMAGE = 'd'   # a wallet, b terminal, c hub, d phone

ICON = {
 'card': '<rect width="20" height="14" x="2" y="5" rx="2"/><path d="M2 10h20"/>',
 'wallet': '<path d="M19 7V4a1 1 0 0 0-1-1H5a2 2 0 0 0 0 4h15a1 1 0 0 1 1 1v4h-3a2 2 0 0 0 0 4h3a1 1 0 0 0 1-1v-2a1 1 0 0 0-1-1"/><path d="M3 5v14a2 2 0 0 0 2 2h15a1 1 0 0 0 1-1v-4"/>',
 'bank': '<path d="M10 18v-7"/><path d="M11.1 2.2a2 2 0 0 1 1.8 0l7.9 3.9c.5.2.3.9-.2.9H3.4c-.5 0-.7-.7-.2-.9z"/><path d="M14 18v-7"/><path d="M18 18v-7"/><path d="M3 22h18"/><path d="M6 18v-7"/>',
 'globe': '<circle cx="12" cy="12" r="10"/><path d="M12 2a14.5 14.5 0 0 0 0 20 14.5 14.5 0 0 0 0-20"/><path d="M2 12h20"/>',
 'check': '<path d="M20 6 9 17l-5-5"/>', 'info': '<circle cx="12" cy="12" r="10"/><path d="M12 16v-4"/><path d="M12 8h.01"/>',
 'shield': '<path d="M20 13c0 5-3.5 7.5-7.66 8.95a1 1 0 0 1-.67-.01C7.5 20.5 4 18 4 13V6a1 1 0 0 1 1-1c2 0 4.5-1.2 6.24-2.72a1.17 1.17 0 0 1 1.52 0C14.51 3.81 17 5 19 5a1 1 0 0 1 1 1z"/><path d="m9 12 2 2 4-4"/>',
 'undo': '<path d="M3 12a9 9 0 1 0 9-9 9.75 9.75 0 0 0-6.74 2.74L3 8"/><path d="M3 3v5h5"/>'}
def ic(n, z=20): return f'<svg width="{z}" height="{z}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{ICON[n]}</svg>'
def data(p, t): return f'data:image/{t};base64,' + base64.b64encode(p.read_bytes()).decode()
def btn(t, h, c=''): return f'<a class="pm-btn {c}" href="{h}">{t}</a>'
def head(d): return f'<div class="pm-head"><p class="pm-eye">{d["eyebrow"]}</p><h2>{d["title"]}</h2>' + (f'<p class="pm-lead">{d["lead"]}</p>' if d.get('lead') else '') + '</div>'
def both(a, b, tag='div'): return f'<{tag} class="only-in">{a}</{tag}><{tag} class="only-gl">{b}</{tag}>'

def steps(l): return '<ol class="pm-steps">' + ''.join(f'<li class="pm-step"><span class="pm-n" aria-hidden="true">{n}</span><h3>{h}</h3><p>{p}</p></li>' for n, (h, p) in enumerate(l, 1)) + '</ol>'

LG = {'Visa': ('w_visa.svg', 'svg+xml', 24), 'Mastercard': ('w_mc.svg', 'svg+xml', 42), 'American Express': ('w_amex.svg', 'svg+xml', 42), 'Discover': ('w_disc.svg', 'svg+xml', 20), 'RuPay': ('w_rupay.svg', 'svg+xml', 26), 'PayPal': ('w_paypal.svg', 'svg+xml', 28), 'PayU': ('o_payu.png', 'png', 28), 'CCAvenue': ('o_cca.jpg', 'jpeg', 42), 'WebMoney': ('o_wm.png', 'png', 28), 'Pay.pw': ('o_paypw.png', 'png', 28)}
def logo(n, h, alt): f, t, _ = LG[n]; return f'<img class="pm-logo" alt="{alt}" style="height:{h}px" src="{data(SRC / "logos" / f, t)}">'
ROWH = {'PayU': 26, 'CCAvenue': 38, 'Pay.pw': 28, 'PayPal': 26, 'WebMoney': 28}
MINI = {'Visa': 11, 'Mastercard': 20, 'RuPay': 12, 'American Express': 20, 'Discover': 10}
DASH = '<span class="pm-dash" aria-hidden="true">–</span><span class="pm-sr">Not available</span>'
def fee_html(f):
    if not f: return DASH
    low = f.startswith('*'); f = f.lstrip('*')
    m = re.match(r'(\S+)(.*)', f)
    return f'<span class="pm-fee{" low" if low else ""}"><b>{m[1]}</b>{"<i>" + m[2].strip() + "</i>" if m[2] else ""}{"<span class=pm-sr> (lowest)</span>" if low else ""}</span>{C.Q}'
def table(cols, rows, cap):
    out = ''
    for name, sub, brands, fees, stmt in rows:
        top = logo(name, ROWH[name], name) if name in LG else f'<span class="pm-word">{ic("bank", 22)}{name}</span>'
        mini = '<span class="pm-mini">' + ''.join(f'<span>{logo(b, MINI[b], b)}</span>' for b in brands) + '</span>' if brands else ''
        if len(fees) == 1: cells = f'<td class="pm-c" colspan="{len(cols)}" data-l="All payments">{fee_html(fees[0])}</td>'
        else: cells = ''.join(f'<td class="pm-c" data-l="{c}">{fee_html(f)}</td>' for c, f in zip(cols, fees))
        st = DASH.replace('Not available', 'Not applicable') if stmt is None else ('<span class="pm-none">Not listed</span>' + C.Q if not stmt else f'<span class="pm-s1">{stmt[0]}</span>' + (f'<span class="pm-s2">or {stmt[1]}</span>' if len(stmt) > 1 else '') + C.Q)
        out += f'<tr><th scope="row"><span class="pm-top">{top}</span><small>{sub}</small>{mini}</th>{cells}<td class="pm-st" data-l="Name on your statement">{st}</td></tr>'
    hd = ''.join(f'<th scope="col" class="pm-c">{c}</th>' for c in cols)
    return f'<figure class="wp-block-table pm-table cols{len(cols)}"><table><caption class="pm-sr">{cap}</caption><thead><tr><th scope="col">Payment method</th>{hd}<th scope="col">Name on your statement</th></tr></thead><tbody>{out}</tbody></table></figure>'
def feature(f): return (f'<div class="pm-feat"><span class="pm-fi">{ic("bank", 26)}</span><div class="pm-ft"><h3>{f["title"]} <em class="pm-tag">{f["tag"]}</em></h3><p>{f["text"]}</p></div>'
    f'<div class="pm-ff"><b>{f["fee"]}</b><span>{f["fee_note"]}{C.Q}</span></div><a class="pm-btn ghost" href="#bank-transfer">{f["link"]}</a></div><h3 class="pm-sub">{C.TABLE_IN_TITLE}</h3>')

def logos(names, rep):
    one = ''.join(f'<div class="pm-li"><img alt="" style="height:{LG[n][2]}px" src="{data(SRC / "logos" / LG[n][0], LG[n][1])}"></div>' for n in names)
    return f'<p class="pm-sr">Accepted: {", ".join(names)}.</p><div class="pm-mq" aria-hidden="true"><div class="pm-tr">' + f'<div class="pm-set">{one}</div>' * (rep * 2) + '</div></div>'

def bub(c, i, t, s): return f'<div class="pm-b {c}"><span class="pm-bi">{ic(i, 18)}</span><span><strong>{t}</strong><small>{s}</small></span></div>'
H, W = C.HERO, C.WITHDRAW
img = data(ROOT / 'images' / f'payment-hero-{HERO_IMAGE}-1024x768.webp', 'webp')
BODY = f'''
<section class="pm-sec pm-hero"><div class="pm-w pm-two"><div>
<p class="pm-eye">{H['eyebrow']}</p><h1>{H['title']}</h1>
<p class="pm-lead">{both(H['lead_in'], H['lead_gl'], 'span')} {H['lead']}</p>
<div class="pm-btns">{btn('Sign in to add funds', '/login')}{btn('Become a reseller', '/signup', 'ghost')}</div>
<div class="pm-ticks">{''.join(f'<span>{ic(i, 16)} {t}</span>' for i, t in H['ticks'])}</div>
</div><div class="pm-himg" data-o="{HERO_IMAGE}" aria-hidden="true"><img width="1024" height="768" alt="" src="{img}">
{bub('b1 only-in', 'card', 'Cards', 'Visa, Mastercard, RuPay')}{bub('b1 only-gl', 'card', 'Cards', 'Visa, Mastercard, Amex')}{bub('b2 only-in', 'bank', 'Bank transfer', 'IMPS, RTGS, NEFT')}{bub('b2 only-gl', 'bank', 'Wire transfer', 'US dollars')}{bub('b3', 'check', 'Funds added', 'Ready to use')}</div></div></section>

<section class="pm-logos"><div class="pm-w"><p class="pm-lbl">{C.LOGO_LINE}</p>{both(logos(C.LOGOS_IN, 1), logos(C.LOGOS_GL, 2))}
<nav class="pm-jump" aria-label="On this page"><a href="#methods">Methods and fees</a><a href="#bank-transfer">{both('Bank transfer', 'Wire transfer', 'span')}</a><a href="#withdraw">Withdraw funds</a><a href="#faq">FAQ</a></nav></div></section>

<section class="pm-sec grey" id="methods"><div class="pm-w">
{head({'eyebrow': 'Methods and fees', 'title': 'Choose how you pay, and see what it costs.', 'lead': C.FEES_LEAD})}
{both(feature(C.FEATURE_IN) + table(C.COLS_IN, C.METHODS_IN, 'Online payment methods and fees in India') + f'<p class="pm-note"><span class="pm-key"></span>{C.LEGEND_IN}</p>', table(C.COLS_GL, C.METHODS_GL, 'Payment methods and fees outside India') + f'<p class="pm-note">{C.LOCAL_GL}</p>')}
</div></section>

<section class="pm-sec" id="bank-transfer"><div class="pm-w">
{both(head(C.BANK_IN) + steps(C.BANK_IN['steps']) + f'<p class="pm-note">{C.BANK_IN["note"]}</p>',
      head(C.BANK_GL) + steps(C.BANK_GL['steps']) + f'<div class="pm-check"><h3>{C.BANK_GL["list_title"]}</h3><ul>' + ''.join(f'<li>{ic("check", 16)}{x}</li>' for x in C.BANK_GL['list']) + '</ul></div>')}
</div></section>

<section class="pm-sec grey" id="withdraw"><div class="pm-w pm-two top"><div>
<p class="pm-eye">{W['eyebrow']}</p><h2>{W['title']}</h2><p class="pm-lead">{W['lead']}</p>
<div class="pm-info"><span>{ic('info', 20)}</span><div><h3>{W['note_title']}</h3><ul>{''.join(f'<li>{x}</li>' for x in W['note'])}</ul></div></div></div>
<ol class="pm-list">{''.join(f'<li><span class="pm-n" aria-hidden="true">{n}</span><div><h3>{h}</h3><p>{p}</p></div></li>' for n, (h, p) in enumerate(W['steps'], 1))}</ol></div></section>

<section class="pm-sec" id="faq"><div class="pm-w narrow">{head({'eyebrow': 'FAQ', 'title': 'Frequently asked questions.'})}
<div class="schema-faq wp-block-yoast-faq-block rc-yoast-faq">{''.join(f'<div class="schema-faq-section"><strong class="schema-faq-question" role="button" tabindex="0" aria-expanded="false" aria-controls="fa{n}">{q}</strong><p class="schema-faq-answer" id="fa{n}">{a}</p></div>' for n, (q, a) in enumerate(C.FAQ))}</div></div></section>

<section class="pm-sec dark"><div class="pm-w narrow">{head(C.CTA)}<div class="pm-btns c">{btn('Become a reseller', '/signup')}{btn('See pricing', '/pricing', 'glass')}</div></div></section>'''
BAR = '<div id="pmbar" role="region" aria-label="Mockup controls"><span>Mockup for review</span><div><button data-v="in">India</button><button data-v="gl">Global</button></div><button id="pmq">Show "confirm" labels</button></div>'

s = (SRC / 'shell.html').read_text(encoding='utf-8')
for k, v in {'{{CSS}}': '<style id="pm">' + (SRC / 'page.css').read_text(encoding='utf-8') + '</style>', '{{BAR}}': BAR,
             '{{BODY}}': f'<div class="entry-content pm-page">{BODY}</div>', '{{JS}}': '<script>' + (SRC / 'page.js').read_text(encoding='utf-8') + '</script>'}.items():
    assert s.count(k) == 1, k
    s = s.replace(k, v)
(ROOT / 'index.html').write_text(s, encoding='utf-8', newline='\n'); print('built', len(s))
