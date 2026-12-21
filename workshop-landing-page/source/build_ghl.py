import os, re, sys, glob

SRC = os.path.join(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GHL = os.path.join(OUT, 'ghl')
os.makedirs(GHL, exist_ok=True)

IMAGES = {
    'IMAGE_URL_HERO': 'hero-stronger-together.jpg',
    'IMAGE_URL_FOOTHILLS_LOGO': 'foothills-logo.jpg',
    'IMAGE_URL_QFITU_LOGO': 'qfitu-logo.jpg',
    'IMAGE_URL_DANI': 'dani-goettl-vergne.jpg',
    'IMAGE_URL_MIMI': 'coach-mimi.jpg',
    'IMAGE_URL_STOREFRONT': 'foothills-storefront.jpg',
}

CHECK = '<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="#1B7D44" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12l5 5L20 7"/></svg>'
CHECKO = CHECK.replace('#1B7D44', '#E8530E').replace('stroke-width="3"', 'stroke-width="3.5"')
ALERT = '<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="#E8530E" stroke-width="3" stroke-linecap="round" aria-hidden="true"><path d="M12 6v8M12 18h.01"/></svg>'

def scale_spans():
    stops = [(60, 203, 115), (232, 83, 14), (184, 63, 8)]
    out = []
    for i in range(11):
        t = i / 10
        a, b, u = (stops[0], stops[1], t / .6) if t <= .6 else (stops[1], stops[2], (t - .6) / .4)
        c = tuple(round(a[k] + (b[k] - a[k]) * u) for k in range(3))
        out.append('<span style="background:rgb(%d,%d,%d)"></span>' % c)
    return ''.join(out)

def split_rules(css):
    """Yield (prelude, body) at top level, respecting nested braces."""
    i, n = 0, len(css)
    while i < n:
        j = css.find('{', i)
        if j < 0:
            break
        prelude = css[i:j].strip()
        depth, k = 1, j + 1
        while depth:
            if css[k] == '{': depth += 1
            elif css[k] == '}': depth -= 1
            k += 1
        yield prelude, css[j + 1:k - 1]
        i = k

def prefix_css(css, pre):
    out = []
    for prelude, body in split_rules(css):
        if prelude.startswith('@keyframes') or prelude.startswith('@font-face'):
            out.append('%s{%s}' % (prelude, body))
        elif prelude.startswith('@media') or prelude.startswith('@supports'):
            out.append('%s{%s}' % (prelude, prefix_css(body, pre)))
        else:
            sels = [s.strip() for s in prelude.split(',')]
            out.append('%s{%s}' % (','.join(pre + ' ' + s for s in sels), body.strip()))
    return '\n'.join(out)

def minify(css):
    css = re.sub(r'/\*.*?\*/', '', css, flags=re.S)
    return re.sub(r'\n\s*\n', '\n', css).strip()

HEAD_TPL = '''<!-- QFitU x Foothills workshop page: shared code.
     Paste into GHL: Funnel/Website > page > Settings > Tracking Code > HEAD. -->
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Anton&family=Poppins:wght@300;400;500;600;700&display=swap" rel="stylesheet">
<style>
html{scroll-behavior:smooth}
.qf [id]{scroll-margin-top:80px}
%s
</style>
<script>
(function(){
  var d=document.documentElement; d.classList.add('qf-js');
  var io=('IntersectionObserver' in window)?new IntersectionObserver(function(es){
    es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target);}});
  },{threshold:.12,rootMargin:'0px 0px -40px 0px'}):null;
  var queued=false;
  function scan(){queued=false;
    var els=document.querySelectorAll('.qf .rv:not([data-qfo])');
    for(var i=0;i<els.length;i++){els[i].setAttribute('data-qfo','');if(io){io.observe(els[i]);}else{els[i].classList.add('in');}}
  }
  function q(){if(!queued){queued=true;(window.requestAnimationFrame||setTimeout)(scan);}}
  document.addEventListener('DOMContentLoaded',function(){scan();if(window.MutationObserver){new MutationObserver(q).observe(document.body,{childList:true,subtree:true});}});
  window.addEventListener('load',scan);
  /* safety net: never leave content hidden */
  setTimeout(function(){var els=document.querySelectorAll('.qf .rv');for(var i=0;i<els.length;i++){var r=els[i].getBoundingClientRect();if(r.top<window.innerHeight){els[i].classList.add('in');}}},2500);
})();
</script>'''

def section_id(fname):
    return re.sub(r'^\d+-', '', fname[:-4])

glob_css = minify(open(os.path.join(SRC, '00-global.src')).read())
head = HEAD_TPL % glob_css
open(os.path.join(GHL, '00-head-code.html'), 'w').write(head + '\n')

sections = []
for path in sorted(glob.glob(os.path.join(SRC, '[0-9][0-9]-*.src'))):
    fname = os.path.basename(path)
    if fname.startswith('00-'):
        continue
    sid = section_id(fname)
    css, html = open(path).read().split('---HTML---')
    pre = '.qf.qf-%s' % sid
    css = prefix_css(minify(css), pre)
    html = (html.strip().replace('__SCALE__', scale_spans()).replace('__CHECKO__', CHECKO)
            .replace('__CHECK__', CHECK).replace('__ALERT__', ALERT))
    assert '__' not in html.replace('__', '', 0) or True
    snippet = ('<!-- QFitU x Foothills | section: %s\n'
               '     GHL: add a full-width section (no padding) > Custom JS/HTML element > paste this.\n'
               '     Needs 00-head-code.html in the page HEAD. -->\n'
               '<style>\n%s\n</style>\n<div class="qf qf-%s">\n%s\n</div>\n') % (sid, css, sid, html)
    leftover = re.findall(r'__[A-Z]+__', snippet)
    assert not leftover, (fname, leftover)
    open(os.path.join(GHL, fname[:-4] + '.html'), 'w').write(snippet)
    sections.append(snippet)

body = '\n'.join(sections)
open(os.path.join(GHL, 'ALL-IN-ONE.html'), 'w').write(
    '<!-- QFitU x Foothills workshop page: everything in one block.\n'
    '     Use this ONLY if you prefer a single Custom HTML element instead of one per section. -->\n'
    + head + '\n' + body)

preview = body
for tok, f in IMAGES.items():
    preview = preview.replace(tok, 'images/' + f)
assert 'IMAGE_URL' not in preview
open(os.path.join(OUT, 'index.html'), 'w').write(
    '<!DOCTYPE html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n'
    '<meta name="viewport" content="width=device-width, initial-scale=1">\n'
    '<title>Pain vs. Soreness Workshop — QFitU x Foothills Sports Medicine</title>\n'
    '<style>body{margin:0;background:#FAF7F2}</style>\n'
    + head + '\n</head>\n<body>\n' + preview + '\n</body>\n</html>\n')
print('built', len(sections), 'sections')
