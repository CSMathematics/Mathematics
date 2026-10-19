import requests
from bs4 import BeautifulSoup
import re
import pandas as pd

url1 = "https://aeitei.gr/index.php?year=2026&pedio=2"
url2 = "https://aeitei.gr/sintelestes-barititas.php?syntelestes=list&year=2026&gel_epal=gel&pedio=2"
headers = {'User-Agent': 'Mozilla/5.0'}

ebe_map = {}
r1 = requests.get(url1, headers=headers)
soup1 = BeautifulSoup(r1.text, 'html.parser')
for tr in soup1.find_all('tr'):
    a = tr.find('a', href=lambda x: x and 'sxoli.php?sxoli=' in x)
    if a:
        code = a['href'].split('=')[1].zfill(4)
        cols = tr.find_all('td')
        if len(cols) > 4:
            ebe_text = cols[4].text.strip()
            m = re.search(r'^(\d+,\d+)', ebe_text)
            if m:
                ebe_map[code] = m.group(1)
            else:
                ebe_map[code] = ebe_text

factors_map = {}
r2 = requests.get(url2, headers=headers)
soup2 = BeautifulSoup(r2.text, 'html.parser')

def short_subject(s):
    s = s.lower()
    if 'γλώσσα' in s: return 'ΓΛ'
    if 'φυσική' in s: return 'ΦΥΣ'
    if 'χημεία' in s: return 'ΧΗΜ'
    if 'μαθηματικά' in s: return 'ΜΑΘ'
    if 'ελεύθερο' in s: return 'ΕΛ.ΣΧ'
    if 'γραμμικό' in s: return 'ΓΡ.ΣΧ'
    if 'αγγλικά' in s: return 'ΑΓΓ'
    return s[:3].upper()

for a in soup2.find_all('a', href=lambda x: x and 'sxoli.php?sxoli=' in x):
    code = a['href'].split('=')[1].zfill(4)
    table = a.find_next('table')
    if table:
        factors = []
        for r in table.find_all('tr'):
            cols = r.find_all(['td', 'th'])
            if len(cols) > 0:
                weight = cols[-1].text.strip()
                full_text = cols[0].text.strip()
                if full_text.endswith(weight):
                    subj = full_text[:-len(weight)].strip()
                else:
                    subj = full_text
                sj = short_subject(subj)
                factors.append(f"{sj}:{weight}")
        factors_map[code] = " - ".join(factors)

df = pd.read_excel('/home/spyros/Μαθηματικά/Φροντιστήριο ΦΙΛΟΜΑΘΕΙΑ/Φυλλάδιο Βάσεων/gel-2026.xls', header=None)
data = df.iloc[3:].copy()
data = data[data[3].astype(str).str.strip() == 'ΓΕΛ ΓΕΝΙΚΗ ΣΕΙΡΑ ΗΜ.']

def contains_2(val):
    if pd.isna(val): return False
    return '2' in str(val).replace(' ', '').split('/')

data = data[data[4].apply(contains_2)]
result = data[[0, 1, 2, 12]].copy()
result.columns = ['Κωδικός', 'Ίδρυμα', 'Σχολή', 'Βάση']
result['Κωδικός'] = result['Κωδικός'].astype(str).str.zfill(4)

print("Sample EBE map (len):", len(ebe_map))
print("Sample Factors map (len):", len(factors_map))

# let's map them
result['ΕΒΕ'] = result['Κωδικός'].map(ebe_map)
result['Συντελεστές'] = result['Κωδικός'].map(factors_map)

print(result[['Κωδικός', 'ΕΒΕ', 'Συντελεστές']].head())
