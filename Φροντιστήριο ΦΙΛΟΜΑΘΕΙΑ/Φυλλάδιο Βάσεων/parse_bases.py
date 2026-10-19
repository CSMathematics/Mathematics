import pandas as pd
import requests
from bs4 import BeautifulSoup
import re
import warnings

warnings.filterwarnings('ignore')

url1 = "https://aeitei.gr/index.php?year=2026&pedio=2"
url2 = "https://aeitei.gr/sintelestes-barititas.php?syntelestes=list&year=2026&gel_epal=gel&pedio=2"
headers = {'User-Agent': 'Mozilla/5.0'}

ebe_map = {}
try:
    r1 = requests.get(url1, headers=headers, timeout=10)
    soup1 = BeautifulSoup(r1.text, 'html.parser')
    for tr in soup1.find_all('tr'):
        a = tr.find('a', href=lambda x: x and 'sxoli.php?sxoli=' in x)
        if a:
            code = a['href'].split('=')[1].zfill(4)
            cols = tr.find_all('td')
            if len(cols) > 4:
                ebe_text = cols[4].text.strip()
                m = re.search(r'(\d+,\d+)', ebe_text)
                if m:
                    ebe_map[code] = m.group(1)
                else:
                    ebe_map[code] = ebe_text
except:
    pass

factors_map = {}
try:
    r2 = requests.get(url2, headers=headers, timeout=10)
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
                    factors.append(f"{sj}:{weight}%")
            badge_html = "".join([f'<span class="factor-badge">{f}</span>' for f in factors])
            factors_map[code] = f'<div class="factors-container">{badge_html}</div>'
except:
    pass

df = pd.read_excel('/home/spyros/Μαθηματικά/Φροντιστήριο ΦΙΛΟΜΑΘΕΙΑ/Φυλλάδιο Βάσεων/gel-2026.xls', header=None)
data = df.iloc[3:].copy()
data = data[data[3].astype(str).str.strip() == 'ΓΕΛ ΓΕΝΙΚΗ ΣΕΙΡΑ ΗΜ.']

def contains_2(val):
    if pd.isna(val): return False
    return '2' in str(val).replace(' ', '').split('/')

data = data[data[4].apply(contains_2)]
result = data[[0, 1, 2, 6, 7, 10, 12]].copy()
result.columns = ['Κωδικός', 'Ίδρυμα', 'Σχολή', 'Θέσεις', 'Επιτυχόντες', 'Πρώτος', 'Βάση']
result['Κωδικός'] = result['Κωδικός'].astype(str).str.zfill(4)
result = result.dropna(subset=['Βάση'])
result['Βάση'] = pd.to_numeric(result['Βάση'], errors='coerce')
result = result.dropna(subset=['Βάση'])
result['Βάση'] = result['Βάση'].astype(int)
result['Πρώτος'] = pd.to_numeric(result['Πρώτος'], errors='coerce').fillna(0).astype(int)
result['Πρώτος'] = result['Πρώτος'].apply(lambda x: str(x) if x > 0 else "-")

def format_ebe(val):
    if pd.isna(val) or val == "-" or not val: return "-"
    try:
        fval = float(str(val).replace(',', '.'))
        return f"{fval:.2f}".replace('.', ',')
    except:
        return str(val)

result['ΕΒΕ'] = result['Κωδικός'].map(ebe_map).apply(format_ebe)
result['Συντελεστές'] = result['Κωδικός'].map(factors_map).fillna("-")
result = result.sort_values(by='Βάση', ascending=False)

html = """<!DOCTYPE html>
<html lang="el">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Βάσεις Σχολών - 2ο Επιστημονικό Πεδίο (2026)</title>
    <link href="https://fonts.googleapis.com/css2?family=Roboto:wght@400;500;700&display=swap" rel="stylesheet">
    <script src="https://cdnjs.cloudflare.com/ajax/libs/html2pdf.js/0.10.1/html2pdf.bundle.min.js"></script>
    <style>
        :root {
            --primary: #1e3a8a;
            --secondary: #3b82f6;
            --bg: #f3f4f6;
            --surface: #ffffff;
            --text-main: #1f2937;
            --text-muted: #4b5563;
            --border: #e5e7eb;
        }

        body {
            font-family: 'Roboto', sans-serif;
            background-color: var(--bg);
            color: var(--text-main);
            margin: 0;
            padding: 40px 20px;
            display: flex;
            flex-direction: column;
            align-items: center;
        }
        
        .toolbar {
            width: 100%;
            max-width: 1400px;
            display: flex;
            justify-content: flex-end;
            margin-bottom: 20px;
            gap: 15px;
        }
        
        .btn {
            color: white;
            border: none;
            padding: 12px 24px;
            border-radius: 8px;
            font-size: 1rem;
            font-weight: 600;
            cursor: pointer;
            display: flex;
            align-items: center;
            gap: 8px;
            transition: all 0.2s;
        }

        .pdf-btn {
            background-color: #ef4444;
            box-shadow: 0 4px 6px rgba(239, 68, 68, 0.2);
        }
        .pdf-btn:hover {
            background-color: #dc2626;
            transform: translateY(-2px);
        }

        .print-btn {
            background-color: #10b981;
            box-shadow: 0 4px 6px rgba(16, 185, 129, 0.2);
        }
        .print-btn:hover {
            background-color: #059669;
            transform: translateY(-2px);
        }

        #printable-area {
            width: 100%;
            max-width: 1400px;
            display: flex;
            flex-direction: column;
            align-items: center;
        }

        .header-section {
            text-align: center;
            margin-bottom: 30px;
            background: #ffffff;
            border: 2px solid var(--primary);
            padding: 30px 40px;
            border-radius: 16px;
            color: var(--primary);
            box-shadow: 0 10px 25px rgba(59, 130, 246, 0.1);
            width: 100%;
            box-sizing: border-box;
        }
        
        .header-section img {
            max-width: 380px;
            margin-bottom: 20px;
            filter: drop-shadow(0px 4px 6px rgba(0, 0, 0, 0.08));
        }

        h1 {
            margin: 0 0 10px 0;
            font-size: 2.2rem;
            font-weight: 700;
        }

        .subtitle {
            font-size: 1.1rem;
            font-weight: 500;
            color: var(--text-muted);
        }

        .table-container {
            width: 100%;
            background-color: var(--surface);
            border-radius: 16px;
            box-shadow: 0 4px 20px rgba(0, 0, 0, 0.05);
            overflow-x: auto;
            border: 1px solid var(--border);
        }

        table {
            width: 100%;
            border-collapse: collapse;
            text-align: left;
            min-width: 1050px;
        }

        thead {
            background-color: #f1f5f9;
            border-bottom: 2px solid var(--border);
        }

        th {
            padding: 16px 12px;
            font-weight: 700;
            font-size: 0.9rem;
            text-transform: uppercase;
            color: var(--text-muted);
            white-space: nowrap;
        }

        td {
            padding: 14px 12px;
            border-bottom: 1px solid var(--border);
            vertical-align: middle;
            font-size: 0.95rem;
        }
        
        tbody tr:nth-child(even) {
            background-color: #f8fafc;
        }
        tbody tr:hover {
            background-color: #eff6ff !important;
        }

        .center-col { text-align: center; }
        .code-col { width: 60px; color: var(--text-muted); font-weight: 500; text-align: center; }
        .base-col { font-weight: 700; font-size: 1.1rem; color: var(--primary); text-align: center; }
        .first-col { font-weight: 600; color: var(--secondary); text-align: center; }
        .ebe-col { font-weight: 600; text-align: center; color: #059669; }
        .factors-col { max-width: 280px; }
        
        .factors-container {
            display: flex;
            flex-wrap: wrap;
            gap: 4px;
        }
        .factor-badge {
            background-color: #eff6ff;
            color: #1e40af;
            padding: 3px 6px;
            border-radius: 4px;
            font-size: 0.8rem;
            font-weight: 600;
            white-space: nowrap;
            border: 1px solid #bfdbfe;
        }
        .school-name {
            font-weight: 600;
            color: var(--text-main);
            font-size: 1.05rem;
            display: block;
            margin-bottom: 4px;
        }
        .institution {
            font-size: 0.85rem;
            color: var(--text-muted);
            display: inline-block;
            background-color: #e2e8f0;
            padding: 2px 8px;
            border-radius: 12px;
            font-weight: 500;
        }

        @media print {
            /* Basic page setup for print */
            @page {
                size: landscape;
                margin: 10mm;
            }
            body {
                background: white;
                padding: 0;
            }
            .no-print {
                display: none !important;
            }
            .table-container {
                box-shadow: none !important;
                border: none !important;
                overflow: visible !important;
            }
            .header-section {
                box-shadow: none !important;
                border: 1px solid #ccc !important;
            }
            /* Make sure table rows don't break ungracefully */
            table {
                page-break-inside: auto;
            }
            tr {
                page-break-inside: avoid;
                page-break-after: auto;
            }
            thead {
                display: table-header-group;
            }
        }
    </style>
</head>
<body>

    <div class="toolbar no-print">
        <button class="btn print-btn" onclick="window.print()">
            <svg xmlns="http://www.w3.org/2000/svg" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><polyline points="6 9 6 2 18 2 18 9"></polyline><path d="M6 18H4a2 2 0 0 1-2-2v-5a2 2 0 0 1 2-2h16a2 2 0 0 1 2 2v5a2 2 0 0 1-2 2h-2"></path><rect x="6" y="14" width="12" height="8"></rect></svg>
            Άμεση Αποθήκευση PDF (Προτείνεται)
        </button>
        <button class="btn pdf-btn" onclick="generatePDF()">
            <svg xmlns="http://www.w3.org/2000/svg" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4"></path><polyline points="7 10 12 15 17 10"></polyline><line x1="12" y1="15" x2="12" y2="3"></line></svg>
            Λήψη ως Εικόνα PDF (Αργό)
        </button>
    </div>

    <div id="printable-area">
        <div class="header-section">
            <img src="Neo_logo.svg" alt="Φροντιστήριο Φιλομάθεια">
            <h1>Βάσεις Σχολών 2026</h1>
            <div class="subtitle">2ο Επιστημονικό Πεδίο: Θετικές & Τεχνολογικές Επιστήμες</div>
        </div>

        <div class="table-container">
            <table>
                <thead>
                    <tr>
                        <th class="code-col">Κωδ.</th>
                        <th>Σχολή & Ίδρυμα</th>
                        <th class="ebe-col">ΕΒΕ</th>
                        <th class="first-col">Πρώτος</th>
                        <th class="base-col">Βάση</th>
                        <th class="center-col">Επιτ. / Θέσεις</th>
                        <th>Συντελεστές Βαρύτητας</th>
                    </tr>
                </thead>
                <tbody>
"""

for _, row in result.iterrows():
    epit = row['Επιτυχόντες'] if pd.notna(row['Επιτυχόντες']) else "-"
    thes = row['Θέσεις'] if pd.notna(row['Θέσεις']) else "-"
    ratio = f"{epit} / {thes}"
    html += f"""                    <tr>
                        <td class="code-col">{row['Κωδικός']}</td>
                        <td>
                            <span class="school-name">{row['Σχολή']}</span>
                            <span class="institution">{row['Ίδρυμα']}</span>
                        </td>
                        <td class="ebe-col">{row['ΕΒΕ']}</td>
                        <td class="first-col">{row['Πρώτος']}</td>
                        <td class="base-col">{row['Βάση']}</td>
                        <td class="center-col">{ratio}</td>
                        <td class="factors-col">{row['Συντελεστές']}</td>
                    </tr>
"""

html += """                </tbody>
            </table>
        </div>
    </div>

    <script>
    function generatePDF() {
        const element = document.getElementById('printable-area');
        
        const opt = {
            margin:       10,
            filename:     'Βάσεις_2ο_Πεδίο_2026.pdf',
            image:        { type: 'jpeg', quality: 0.95 },
            html2canvas:  { scale: 1, useCORS: true, logging: false },
            jsPDF:        { unit: 'mm', format: 'a4', orientation: 'landscape' },
            pagebreak:    { mode: 'css' }
        };

        const btn = document.querySelector('.pdf-btn');
        const originalText = btn.innerHTML;
        btn.innerHTML = 'Παρακαλώ περιμένετε...';
        btn.disabled = true;

        html2pdf().set(opt).from(element).save().then(() => {
            btn.innerHTML = originalText;
            btn.disabled = false;
        });
    }
    </script>
</body>
</html>
"""

with open('/home/spyros/Μαθηματικά/Φροντιστήριο ΦΙΛΟΜΑΘΕΙΑ/Φυλλάδιο Βάσεων/bases_2nd_field_2026.html', 'w', encoding='utf-8') as f:
    f.write(html)
