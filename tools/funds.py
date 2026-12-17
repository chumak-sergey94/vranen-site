#!/usr/bin/env python3
"""Обновление funds.json (суммы сборов на сайте).

  python3 tools/funds.py sync                       — робот: сумма цели Boosty + пересчёт ручных записей в USD
  python3 tools/funds.py add metro 1000 KZT [заметка] — записать ручной донат (Kaspi и т.п.)

Курсы — ЦБ РФ (cbr-xml-daily.ru), USD считается на момент записи.
"""
import json, sys, datetime, pathlib, urllib.request

F = pathlib.Path(__file__).resolve().parent.parent / 'funds.json'
UA = {'User-Agent': 'vranen-site-funds/1.0'}

def get(url):
    with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=30) as r:
        return json.load(r)

def rub_per(cur):
    if cur == 'RUB':
        return 1.0
    v = get('https://www.cbr-xml-daily.ru/daily_json.js')['Valute'][cur]
    return v['Value'] / v['Nominal']

def now():
    return datetime.datetime.now(datetime.timezone.utc).replace(microsecond=0).isoformat()

def save(d):
    F.write_text(json.dumps(d, ensure_ascii=False, indent=2) + '\n')

def boosty(d):
    b = d['boosty']
    if not b.get('blog'):
        print('blog не задан — пропуск'); return False
    data = get(f"https://api.boosty.to/v1/target/{b['blog']}/")
    items = data.get('data', data) if isinstance(data, dict) else data
    money = [t for t in items if isinstance(t, dict) and t.get('type', 'money') == 'money' and 'currentSum' in t]
    if not money:
        print('цель на Boosty не найдена'); return False
    t = money[0]
    # currentSum приходит в валюте зрителя; рубли берём явно
    rub = float((t.get('currencyCurrentSums') or {}).get('RUB', t['currentSum']))
    if rub == b.get('total_rub'):
        print('без изменений'); return False
    rate = rub_per('USD')
    b.update(total_rub=rub, total_usd=round(rub / rate, 2), rate_rub_usd=round(rate, 4))
    d['updated'] = now(); print('boosty', rub, 'RUB'); return True

def rates(d):
    """Курсы для показа сумм в ₽ и ₸ на сайте (ЦБ РФ)."""
    v = get('https://www.cbr-xml-daily.ru/daily_json.js')
    usd = v['Valute']['USD']['Value'] / v['Valute']['USD']['Nominal']
    kzt = v['Valute']['KZT']['Value'] / v['Valute']['KZT']['Nominal']
    r = {'rub': round(usd, 2), 'kzt': round(usd / kzt, 1), 'date': v['Date'][:10]}
    if d.get('rates') == r:
        return False
    d['rates'] = r; print('курсы', r); return True

def to_usd(amount, cur):
    return round(amount if cur == 'USD' else amount * rub_per(cur) / rub_per('USD'), 2)

def add(d, game, amount, cur, note=''):
    assert game in d['games'], f'нет игры {game}'
    amount = float(amount); cur = cur.upper()
    try:
        usd = to_usd(amount, cur)
    except Exception as e:  # нет сети — пересчитает робот
        usd = None; print('курс недоступен, usd заполнит робот:', e)
    d['manual'].append({'game': game, 'date': now(), 'amount': amount, 'currency': cur, 'usd': usd, 'note': note})
    d['updated'] = now(); print(f'+{amount} {cur} = {usd} USD → {game}'); return True

def fill(d):
    ch = False
    for e in d['manual']:
        if e.get('usd') is None:
            e['usd'] = to_usd(e['amount'], e['currency']); ch = True
    return ch

if __name__ == '__main__':
    d = json.loads(F.read_text())
    cmd = sys.argv[1]
    if cmd == 'sync':
        changed = fill(d)
        changed = boosty(d) or changed
        try:
            changed = rates(d) or changed
        except Exception as e:
            print('курсы недоступны:', e)
    else:
        changed = add(d, *sys.argv[2:5], ' '.join(sys.argv[5:]))
    if changed:
        save(d)
