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
 'hash': '<path d="M4 9h16"/><path d="M4 15h16"/><path d="M10 3 8 21"/><path d="M16 3l-2 18"/>',
 'payee': '<path d="M16 21v-2a4 4 0 0 0-4-4H6a4 4 0 0 0-4 4v2"/><circle cx="9" cy="7" r="4"/><path d="M19 8v6"/><path d="M22 11h-6"/>',
 'send': '<path d="m22 2-7 20-4-9-9-4Z"/><path d="M22 2 11 13"/>',
 'ticket': '<path d="M15 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V7Z"/><path d="M14 2v5h6"/><path d="M8 13h8"/><path d="M8 17h5"/>',
 'chat': '<path d="M21 15a2 2 0 0 1-2 2H7l-4 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2z"/>',
 'arrow': '<path d="M5 12h14"/><path d="m12 5 7 7-7 7"/>',
 'undo': '<path d="M3 12a9 9 0 1 0 9-9 9.75 9.75 0 0 0-6.74 2.74L3 8"/><path d="M3 3v5h5"/>'}
def ic(n, z=20): return f'<svg width="{z}" height="{z}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{ICON[n]}</svg>'
def data(p, t): return f'data:image/{t};base64,' + base64.b64encode(p.read_bytes()).decode()
def btn(t, h, c=''): return f'<a class="pm-btn {c}" href="{h}">{t}</a>'
def head(d): return f'<div class="pm-head"><p class="pm-eye">{d["eyebrow"]}</p><h2>{d["title"]}</h2>' + (f'<p class="pm-lead">{d["lead"]}</p>' if d.get('lead') else '') + '</div>'
def both(a, b, tag='div'): return f'<{tag} class="only-in">{a}</{tag}><{tag} class="only-gl">{b}</{tag}>'

def steps(l):
    return '<ol class="pm-steps">' + ''.join(f'<li class="pm-step"><span class="pm-si">{ic(i, 24)}</span><span class="pm-sn">Step {n}</span><h3>{h}</h3><p>{p}</p></li>' for n, (i, h, p) in enumerate(l, 1)) + '</ol>'
def help_bar(h): return f'<div class="pm-help"><span class="pm-hi">{ic("chat", 24)}</span><div><h3>{h[0]}</h3><p>{h[1]}</p></div><a class="pm-btn" href="{C.HELP}">{h[2]}{ic("arrow", 18)}</a></div>'

LG = {'Visa': ('w_visa.svg', 'svg+xml', 24), 'Mastercard': ('w_mc.svg', 'svg+xml', 42), 'American Express': ('w_amex.svg', 'svg+xml', 42), 'Discover': ('w_disc.svg', 'svg+xml', 20), 'RuPay': ('w_rupay.svg', 'svg+xml', 26), 'PayPal': ('w_paypal.svg', 'svg+xml', 28), 'PayU': ('o_payu.png', 'png', 28), 'CCAvenue': ('o_cca.jpg', 'jpeg', 42), 'WebMoney': ('o_wm.png', 'png', 28), 'Pay.pw': ('o_paypw.png', 'png', 28)}
CARD = {'PayU': ('card_payu.png', 'png', 24), 'CCAvenue': ('card_ccavenue.png', 'png', 24), 'Pay.pw': ('card_paypw.png', 'png', 27), 'PayPal': ('w_paypal.svg', 'svg+xml', 27), 'WebMoney': ('card_webmoney.png', 'png', 27)}
MINI = {'Visa': 11, 'Mastercard': 20, 'RuPay': 12, 'American Express': 20, 'Discover': 9}
def img(f, t, h, alt): return f'<img alt="{alt}" style="height:{h}px" src="{data(SRC / "logos" / f, t)}">'
def feature(f):
    return (f'<div class="pm-feat"><span class="pm-tag">{f["tag"]}</span><h3>{f["title"]}</h3><p class="pm-big"><b>{f["fee"]}</b> {f["fee_note"]}{C.Q}</p>'
            '<ul>' + ''.join(f'<li>{ic("check", 18)}<span>{p}</span></li>' for p in f['points']) + f'</ul><a class="pm-btn white" href="#bank-transfer">{f["link"]}</a></div>')
def card(name, fees, brands, stmt):
    top = img(*CARD[name], name) if name in CARD else name
    rows = ''.join(f'<div><dt>{k}</dt><dd>{v}{C.Q}</dd></div>' for k, v in fees)
    mini = '<div class="pm-mini">' + ''.join(f'<span>{img(LG[b][0], LG[b][1], MINI[b], b)}</span>' for b in brands) + '</div>' if brands else ''
    foot = f'<p class="pm-stmt"><span>On your statement</span>{stmt}{C.Q}</p>' if stmt else ''
    return f'<article class="pm-pay"><h3>{top}</h3><dl>{rows}</dl>{mini}{foot}</article>'
def fees(f, rows): return f'<div class="pm-fees">{feature(f)}<div class="pm-grid">' + ''.join(card(*r) for r in rows) + '</div></div>'

def table(rows, cap):
    out = ''
    for i, name, sub, fees, stmt, tag in rows:
        fee = ''.join(f'<span class="pm-f"><b>{a}</b>{" " + n if n else ""}</span>' for a, n in fees)
        st = stmt + C.Q if stmt else '<span class="pm-none">Not listed</span>' + C.Q if name == 'WebMoney' else '<span class="pm-none">Not applicable</span>'
        out += (f'<tr><th scope="row"><div class="pm-m"><span class="pm-ic">{ic(i)}</span><span><strong>{name}'
                + (f'<em class="pm-tag">{tag}</em>' if tag else '') + f'</strong><small>{sub}</small></span></div></th>'
                f'<td data-l="Transaction fee"><div>{fee}{C.Q}</div></td><td data-l="Name on your statement"><div>{st}</div></td></tr>')
    return f'<figure class="wp-block-table pm-table"><table><caption class="pm-sr">{cap}</caption><thead><tr><th scope="col">Payment method</th><th scope="col">Transaction fee</th><th scope="col">Name on your statement</th></tr></thead><tbody>{out}</tbody></table></figure>'

def logos(names, rep):
    one = ''.join(f'<div class="pm-li"><img alt="" style="height:{LG[n][2]}px" src="{data(SRC / "logos" / LG[n][0], LG[n][1])}"></div>' for n in names)
    return f'<p class="pm-sr">Accepted: {", ".join(names)}.</p><div class="pm-mq" aria-hidden="true"><div class="pm-tr">' + f'<div class="pm-set">{one}</div>' * (rep * 2) + '</div></div>'

def bub(c, i, t, s): return f'<div class="pm-b {c}"><span class="pm-bi">{ic(i, 18)}</span><span><strong>{t}</strong><small>{s}</small></span></div>'
H, W = C.HERO, C.WITHDRAW
hero_img = data(ROOT / 'images' / f'payment-hero-{HERO_IMAGE}-1024x768.webp', 'webp')
BODY = f'''
<section class="pm-sec pm-hero"><div class="pm-w pm-two"><div>
<p class="pm-eye">{H['eyebrow']}</p><h1>{H['title']}</h1>
<p class="pm-lead">{both(H['lead_in'], H['lead_gl'], 'span')} {H['lead']}</p>
<div class="pm-btns">{btn('Sign in to add funds', '/login')}{btn('Become a reseller', '/signup', 'ghost')}</div>
<div class="pm-ticks">{''.join(f'<span>{ic(i, 16)} {t}</span>' for i, t in H['ticks'])}</div>
</div><div class="pm-himg" data-o="{HERO_IMAGE}" aria-hidden="true"><img width="1024" height="768" alt="" src="{hero_img}">
{bub('b1 only-in', 'card', 'Cards', 'Visa, Mastercard, RuPay')}{bub('b1 only-gl', 'card', 'Cards', 'Visa, Mastercard, Amex')}{bub('b2 only-in', 'bank', 'Bank transfer', 'IMPS, RTGS, NEFT')}{bub('b2 only-gl', 'bank', 'Wire transfer', 'US dollars')}{bub('b3', 'check', 'Funds added', 'Ready to use')}</div></div></section>

<section class="pm-logos"><div class="pm-w"><p class="pm-lbl">{C.LOGO_LINE}</p>{both(logos(C.LOGOS_IN, 1), logos(C.LOGOS_GL, 2))}</div></section>
<nav class="pm-jump" aria-label="On this page"><div class="pm-w"><a href="#methods">{ic('card')}<span>Methods and fees</span></a><a href="#bank-transfer">{ic('bank')}{both('Bank transfer', 'Wire transfer', 'span')}</a><a href="#withdraw">{ic('undo')}<span>Withdraw funds</span></a><a href="#faq">{ic('info')}<span>FAQ</span></a></div></nav>

<section class="pm-sec grey" id="methods"><div class="pm-w">
{head({'eyebrow': 'Methods and fees', 'title': 'Choose how you pay, and see what it costs.', 'lead': C.FEES_LEAD})}
<div class="only-cards">{both(fees(C.FEATURE_IN, C.METHODS_IN), fees(C.FEATURE_GL, C.METHODS_GL))}</div>
<div class="only-table">{both(table(C.TABLE_IN, 'Payment methods and fees in India'), table(C.TABLE_GL, 'Payment methods and fees outside India') + f'<p class="pm-note">{C.LOCAL_GL}</p>')}</div>
</div></section>

<section class="pm-sec" id="bank-transfer"><div class="pm-w">
{both(head(C.BANK_IN) + steps(C.BANK_IN['steps']) + help_bar(C.BANK_IN['help']),
      head(C.BANK_GL) + steps(C.BANK_GL['steps']) + f'<div class="pm-check"><h3>{C.BANK_GL["list_title"]}</h3><ul>' + ''.join(f'<li>{ic("check", 16)}{x}</li>' for x in C.BANK_GL['list']) + '</ul></div>' + help_bar(C.BANK_GL['help']))}
</div></section>

<section class="pm-sec grey" id="withdraw"><div class="pm-w pm-two top"><div>
<p class="pm-eye">{W['eyebrow']}</p><h2>{W['title']}</h2><p class="pm-lead">{W['lead']}</p>
<div class="pm-info"><span>{ic('info', 20)}</span><div><h3>{W['note_title']}</h3><ul>{''.join(f'<li>{x}</li>' for x in W['note'])}</ul></div></div></div>
<ol class="pm-list">{''.join(f'<li><span class="pm-n" aria-hidden="true">{n}</span><div><h3>{h}</h3><p>{p}</p></div></li>' for n, (h, p) in enumerate(W['steps'], 1))}</ol></div></section>

<section class="pm-sec" id="faq"><div class="pm-w narrow">{head({'eyebrow': 'FAQ', 'title': 'Frequently asked questions.'})}
<div class="schema-faq wp-block-yoast-faq-block rc-yoast-faq">{''.join(f'<div class="schema-faq-section"><strong class="schema-faq-question" role="button" tabindex="0" aria-expanded="false" aria-controls="fa{n}">{q}</strong><p class="schema-faq-answer" id="fa{n}">{a}</p></div>' for n, (q, a) in enumerate(C.FAQ))}</div></div></section>

<section class="pm-sec dark"><div class="pm-w narrow">{head(C.CTA)}<div class="pm-btns c">{btn('Become a reseller', '/signup')}{btn('See pricing', '/pricing', 'glass')}</div></div></section>'''
BAR = '<div id="pmbar" role="region" aria-label="Mockup controls"><span>Mockup for review</span><div><button data-v="in">India</button><button data-v="gl">Global</button></div><div><span>Fees as</span><button data-f="cards">Cards</button><button data-f="table">Table</button></div><button id="pmq">Show "confirm" labels</button></div><div id="pmnote" role="status"></div>'

s = (SRC / 'shell.html').read_text(encoding='utf-8')
for k, v in {'{{CSS}}': '<style id="pm">' + (SRC / 'page.css').read_text(encoding='utf-8') + '</style>', '{{BAR}}': BAR,
             '{{BODY}}': f'<div class="entry-content pm-page">{BODY}</div>', '{{JS}}': '<script>' + (SRC / 'page.js').read_text(encoding='utf-8') + '</script>'}.items():
    assert s.count(k) == 1, k
    s = s.replace(k, v)
(ROOT / 'index.html').write_text(s, encoding='utf-8', newline='\n'); print('built', len(s))
