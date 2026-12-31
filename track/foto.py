import datetime
import glob
import json
import os
import re
import sys

from playwright.sync_api import sync_playwright

BASE = os.path.dirname(os.path.abspath(__file__))
FOTOS = os.path.join(BASE, 'fotos')
URL = os.environ.get('FOTO_URL', 'https://mark01ar.github.io/RF/')
COMMIT = os.environ.get('GITHUB_SHA', '')[:7]
VERSION = 1
MIN_VIVO = 0.85
JS = r'''() => {
  const r = (x, d) => x == null || !isFinite(x) ? null : +(+x).toFixed(d);
  const S = {};
  gsrows(true).forEach(o => S[o.tk] = o);
  const F = {};
  FV.on.forEach(o => F[o.tk] = o);
  const on = ON.map(o => {
    const s = S[o.tk], f = F[o.tk] || {}, a = ANAL[o.tk] || {};
    const m = !s ? 'fuera de la lectura' : s.ptr ? 'en revision' : s.pt0 > 0 && s.pt === 0 ? (s.ptc ? 'sobre el call' : 'score bajo') : '';
    return [o.tk, o.emp, o.ley === 'A' ? 'ARG' : 'NY', s ? s.cs : (f.cs ?? null), s ? gslab(s.pt)[0] : null, m, r(o.px, 3), r(a.y * 100, 2), r(a.md, 2), s ? s.sp : null, s ? s.fair : null, s ? s.v : null, VIVO && VIVO.has(o.tk) ? 1 : 0];
  });
  const em = {};
  Object.keys(FICHAS).forEach(k => {
    const t = FICHAS[k];
    em[k] = [t.score, ...t.parts.map(p => p[2]), t.parts[1] ? t.parts[1][0] : null, t.fecha];
  });
  return {on, em, vivo: VIVO ? VIVO.size : 0, indice_ny_pb: r(IXL, 0), riesgo_pais: RPV ? RPV.v : null, canje: r(CJV, 2)};
}'''


def leer():
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page()
        pg.goto(URL + ('&' if '?' in URL else '?') + 'foto=' + str(int(datetime.datetime.now().timestamp())), wait_until='load', timeout=90000)
        for _ in range(3):
            try:
                pg.wait_for_function('() => VIVO && VIVO.size > 0', timeout=40000)
                break
            except Exception:
                pg.evaluate('() => { vivo(); }')
        pg.wait_for_timeout(4000)
        d = pg.evaluate(JS)
        b.close()
    return d


def main():
    hoy = (datetime.datetime.now(datetime.timezone.utc) - datetime.timedelta(hours=3))
    f = hoy.date().isoformat()
    destino = os.path.join(FOTOS, f + '.json')
    if os.path.exists(destino):
        print('ya existe', f)
        return 0
    d = leer()
    n = len(d['on'])
    if n < 100 or d['vivo'] < MIN_VIVO * n:
        print('precios en vivo insuficientes', d['vivo'], 'de', n)
        return 1
    previas = sorted(x for x in glob.glob(os.path.join(FOTOS, '*.json')) if re.search(r'\d{4}-\d\d-\d\d\.json$', x))
    if previas:
        ant = {x[0]: x[6] for x in json.load(open(previas[-1], encoding='utf-8'))['on']}
        com = [x for x in d['on'] if x[0] in ant]
        if com and sum(x[6] == ant[x[0]] for x in com) >= 0.97 * len(com):
            print('sin rueda nueva desde', os.path.basename(previas[-1]))
            return 0
    out = {
        'fecha': f,
        'hora': hoy.strftime('%H:%M'),
        'version': VERSION,
        'pagina': COMMIT,
        'vivo': d['vivo'],
        'indice_ny_pb': d['indice_ny_pb'],
        'riesgo_pais': d['riesgo_pais'],
        'canje': d['canje'],
        'campos_on': ['ticker', 'emisor', 'ley', 'score', 'senal', 'motivo', 'precio_mep', 'tir_mep', 'duration', 'spread_pb', 'justo_pb', 'votos', 'precio_en_vivo'],
        'campos_emisor': ['score', 'balance', 'calificacion', 'cualitativo', 'ajuste', 'fuente_calificacion', 'fuente_balance'],
        'on': d['on'],
        'emisores': d['em'],
    }
    os.makedirs(FOTOS, exist_ok=True)
    cab = {k: v for k, v in out.items() if k not in ('on', 'emisores')}
    c = lambda x: json.dumps(x, ensure_ascii=False, separators=(',', ':'))
    txt = json.dumps(cab, ensure_ascii=False)[:-1] + ',\n"on":[\n' + ',\n'.join(c(x) for x in out['on']) + '\n],\n"emisores":{\n' + ',\n'.join(c(k) + ':' + c(v) for k, v in out['emisores'].items()) + '\n}}\n'
    json.loads(txt)
    open(destino, 'w', encoding='utf-8').write(txt)
    print('guardada', f, n, 'ONs', d['vivo'], 'en vivo', len(txt) // 1024, 'KB')
    return 0


if __name__ == '__main__':
    sys.exit(main())
