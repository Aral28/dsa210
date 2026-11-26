"""Converts Midas monthly account statements (PDF) into CSV tables.
Usage: python src/parse_midas.py data/raw data/processed
Note: Personal information (name, national ID, address, IBAN) is never written to the outputs.
Requires: poppler-utils (pdftotext)
The regexes match the Turkish labels used in the Midas statements, so they stay in Turkish.
"""
import subprocess, re, sys, glob, csv
from datetime import datetime
num = lambda s: float(s.replace('.','').replace(',','.')) if ',' in s else float(s)
OUT = sys.argv[2] if len(sys.argv)>2 else 'data/processed'
import os; os.makedirs(OUT, exist_ok=True)
trades, cash, snaps, holds, divs = [], [], [], [], []
trade_re = re.compile(r'^\s*(\d\d/\d\d/\d\d \d\d:\d\d:\d\d)\s+(Limit Emri|Piyasa Emri)\s+(\S+)\s+(Alış|Satış)\s+(Gerçekleşti|İptal Edildi)\s+USD\s+(\S+)\s+(\S+)\s+(\S+)\s+(\S+)\s+(\S+)\s+(\S+)\s*$')
cash_re = re.compile(r'^\s*(\d\d/\d\d/\d\d \d\d:\d\d:\d\d)\s+(\d\d/\d\d/\d\d \d\d:\d\d:\d\d)\s+(Para Yatırma|Para Çekme|Döviz Alış|Döviz Satış|Diğer Gelir)\s+(.*?)\s+(Gerçekleşti|İptal Edildi)\s+([\d.,]+) USD')
hold_re = re.compile(r'^\s*([A-Z]+) - .*?\s{2,}([\d,]+)\s+([\d,]+) USD\s+(-?[\d,]+) USD\s+([\d,]+) USD')
div_re = re.compile(r'^\s*(\d\d/\d\d/\d\d)\s+([A-Z]+) - .*?\s+([\d,]+) USD\s+([\d,]+) USD\s+([\d,]+) USD')
for f in sorted(glob.glob(sys.argv[1]+'/*.pdf')):
    t = subprocess.run(['pdftotext','-layout',f,'-'],capture_output=True,text=True).stdout
    per = re.search(r'(\d\d/\d\d/\d\d) - (\d\d/\d\d/\d\d) HESAP', t).group(2)
    g = lambda k: re.search(k+r'\s*:\s*([\d.,]+)', t).group(1)
    snaps.append(dict(month_end=per, cash_usd=float(g('Nakit Bakiye')), portfolio_usd=float(g('Toplam Portföy Değeri')), volume_usd=num(g('İşlem Hacmi'))))
    for line in t.splitlines():
        if m:=trade_re.match(line):
            d,typ,sym,side,st,qo,amt,qf,px,fee,tot = m.groups()
            trades.append(dict(datetime=d,order_type='limit' if typ.startswith('Limit') else 'market',symbol=sym,side='buy' if side=='Alış' else 'sell',
              status='filled' if st=='Gerçekleşti' else 'cancelled',order_qty=qo,order_amount=amt,filled_qty=num(qf),price=None if px=='-' else num(px),
              fee=0 if fee=='-' else num(fee),total=num(tot)))
        elif m:=cash_re.match(line):
            _,d,typ,desc,st,amt = m.groups()
            fx = re.search(r'([\d,]+) USD/TRY', desc)
            desc = 'Akbank (IBAN gizlendi)' if 'TR' in desc and 'Akbank' in desc else desc
            cash.append(dict(datetime=d,type=typ,description=desc,usd=num(amt),usdtry=num(fx.group(1)) if fx else None))
        elif m:=div_re.match(line):
            divs.append(dict(date=m[1],symbol=m[2],gross=num(m[3]),withholding=num(m[4]),net=num(m[5])))
        elif (m:=hold_re.match(line)) and 'Sermaye' not in line:
            holds.append(dict(month_end=per,symbol=m[1],qty=num(m[2]),avg_cost=num(m[3]),unrealized_pl=num(m[4]),value=num(m[5])))
def w(name, rows):
    with open(f'{OUT}/{name}.csv','w',newline='') as fh:
        wr=csv.DictWriter(fh,fieldnames=rows[0].keys()); wr.writeheader(); wr.writerows(rows)
    print(name, len(rows))
for n,r in [('trades',trades),('cash_flows',cash),('monthly_snapshots',snaps),('holdings',holds),('dividends',divs)]: w(n,r)
