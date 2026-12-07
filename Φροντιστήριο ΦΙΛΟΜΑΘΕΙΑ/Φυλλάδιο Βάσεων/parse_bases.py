import pandas as pd
import requests
from bs4 import BeautifulSoup
import re
import os
import json
import warnings

warnings.filterwarnings('ignore')

CACHE_FILE = '/home/spyros/Μαθηματικά/Φροντιστήριο ΦΙΛΟΜΑΘΕΙΑ/Φυλλάδιο Βάσεων/cache_data_all.json'
EXCEL_FILE = '/home/spyros/Μαθηματικά/Φροντιστήριο ΦΙΛΟΜΑΘΕΙΑ/Φυλλάδιο Βάσεων/gel-2026.xls'

FIELDS_INFO = {
    1: {
        'num': '1',
        'name': '1ο Επιστημονικό Πεδίο: Ανθρωπιστικές, Νομικές & Κοινωνικές Επιστήμες',
        'pedio_title': '1ο ΕΠΙΣΤΗΜΟΝΙΚΟ ΠΕΔΙΟ',
        'pedio_subtitle': 'ΑΝΘΡΩΠΙΣΤΙΚΕΣ, ΝΟΜΙΚΕΣ & ΚΟΙΝΩΝΙΚΕΣ ΕΠΙΣΤΗΜΕΣ',
        'short_name': '1ο Πεδίο (Ανθρωπιστικές)',
        'filename': 'bases_1st_field_2026.html',
    },
    2: {
        'num': '2',
        'name': '2ο Επιστημονικό Πεδίο: Θετικές & Τεχνολογικές Επιστήμες',
        'pedio_title': '2ο ΕΠΙΣΤΗΜΟΝΙΚΟ ΠΕΔΙΟ',
        'pedio_subtitle': 'ΘΕΤΙΚΕΣ & ΤΕΧΝΟΛΟΓΙΚΕΣ ΕΠΙΣΤΗΜΕΣ',
        'short_name': '2ο Πεδίο (Θετικές)',
        'filename': 'bases_2nd_field_2026.html',
    },
    3: {
        'num': '3',
        'name': '3ο Επιστημονικό Πεδίο: Επιστήμες Υγείας & Ζωής',
        'pedio_title': '3ο ΕΠΙΣΤΗΜΟΝΙΚΟ ΠΕΔΙΟ',
        'pedio_subtitle': 'ΕΠΙΣΤΗΜΕΣ ΥΓΕΙΑΣ & ΖΩΗΣ',
        'short_name': '3ο Πεδίο (Υγείας)',
        'filename': 'bases_3rd_field_2026.html',
    },
    4: {
        'num': '4',
        'name': '4ο Επιστημονικό Πεδίο: Επιστήμες Οικονομίας & Πληροφορικής',
        'pedio_title': '4ο ΕΠΙΣΤΗΜΟΝΙΚΟ ΠΕΔΙΟ',
        'pedio_subtitle': 'ΕΠΙΣΤΗΜΕΣ ΟΙΚΟΝΟΜΙΑΣ & ΠΛΗΡΟΦΟΡΙΚΗΣ',
        'short_name': '4ο Πεδίο (Οικονομίας-Πληροφορικής)',
        'filename': 'bases_4th_field_2026.html',
    }
}

headers = {'User-Agent': 'Mozilla/5.0'}

cache = {}
if os.path.exists(CACHE_FILE):
    try:
        with open(CACHE_FILE, 'r', encoding='utf-8') as f:
            cache = json.load(f)
    except Exception:
        cache = {}

def short_subject(s):
    s_clean = s.strip()
    s_lower = s_clean.lower()
    if 'γλώσσα' in s_lower or 'λογοτεχνία' in s_lower: return 'ΓΛ'
    if 'αρχαία' in s_lower: return 'ΑΡΧ'
    if 'ιστορία' in s_lower: return 'ΙΣΤ'
    if 'λατινικά' in s_lower: return 'ΛΑΤ'
    if 'μαθηματικ' in s_lower: return 'ΜΑΘ'
    if 'φυσική' in s_lower: return 'ΦΥΣ'
    if 'χημεία' in s_lower: return 'ΧΗΜ'
    if 'βιολογία' in s_lower: return 'ΒΙΟ'
    if 'πληροφορικ' in s_lower: return 'ΠΛΗ'
    if 'οικονομία' in s_lower: return 'ΟΙΚ'
    if 'αγγλικά' in s_lower: return 'ΑΓΓ'
    if 'γαλλικά' in s_lower: return 'ΓΑΛ'
    if 'γερμανικά' in s_lower: return 'ΓΕΡ'
    if 'ιταλικά' in s_lower: return 'ΙΤΑ'
    if 'ισπανικά' in s_lower: return 'ΙΣΠ'
    if 'ελεύθερο' in s_lower: return 'ΕΛ.ΣΧ'
    if 'γραμμικό' in s_lower: return 'ΓΡ.ΣΧ'
    if 'μουσική αντίληψη' in s_lower or 'αρμονία' in s_lower: return 'ΜΟΥΣ.Θ'
    if 'μουσική εκτέλεση' in s_lower or 'ερμηνεία' in s_lower: return 'ΜΟΥΣ.Ε'
    if 'αγωνίσματα' in s_lower: return 'ΑΓΩΝ'
    if 'ειδικό' in s_lower: return 'ΕΙΔ.Μ'
    return s_clean[:4].upper()

# Scrape missing fields if any
need_save = False
for p in [1, 2, 3, 4]:
    p_str = str(p)
    if p_str not in cache or not cache[p_str].get('ebe') or not cache[p_str].get('factors'):
        print(f"Scraping data for Field {p}...")
        ebe_map = {}
        factors_map = {}
        
        # 1. EBE
        url1 = f"https://aeitei.gr/index.php?year=2026&pedio={p}"
        try:
            r1 = requests.get(url1, headers=headers, timeout=12)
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
        except Exception as e:
            print(f"Error scraping EBE for field {p}:", e)

        # 2. Factors
        url2 = f"https://aeitei.gr/sintelestes-barititas.php?syntelestes=list&year=2026&gel_epal=gel&pedio={p}"
        try:
            r2 = requests.get(url2, headers=headers, timeout=12)
            soup2 = BeautifulSoup(r2.text, 'html.parser')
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
                            if subj and weight:
                                sj = short_subject(subj)
                                factors.append(f"{sj}:{weight}%")
                    badge_html = "".join([f'<span class="factor-badge">{f}</span>' for f in factors])
                    factors_map[code] = f'<div class="factors-container">{badge_html}</div>'
        except Exception as e:
            print(f"Error scraping factors for field {p}:", e)

        cache[p_str] = {'ebe': ebe_map, 'factors': factors_map}
        need_save = True

if need_save:
    try:
        with open(CACHE_FILE, 'w', encoding='utf-8') as f:
            json.dump(cache, f, ensure_ascii=False)
        print("Cache saved successfully.")
    except Exception as e:
        print("Error saving cache:", e)

# Read Excel once
df = pd.read_excel(EXCEL_FILE, header=None)
data_all = df.iloc[3:].copy()
data_all = data_all[data_all[3].astype(str).str.strip() == 'ΓΕΛ ΓΕΝΙΚΗ ΣΕΙΡΑ ΗΜ.']

def format_ebe(val):
    if pd.isna(val) or val == "-" or not val: return "-"
    try:
        fval = float(str(val).replace(',', '.'))
        return f"{fval:.2f}".replace('.', ',')
    except:
        return str(val)

def generate_field_html(field_num):
    f_info = FIELDS_INFO[field_num]
    field_str = str(field_num)
    
    # Filter for this field
    def belongs_to_field(v):
        if pd.isna(v): return False
        return field_str in str(v).replace(' ', '').split('/')

    data_field = data_all[data_all[4].apply(belongs_to_field)].copy()
    res = data_field[[0, 1, 2, 6, 7, 10, 12]].copy()
    res.columns = ['Κωδικός', 'Ίδρυμα', 'Σχολή', 'Θέσεις', 'Επιτυχόντες', 'Πρώτος', 'Βάση']
    res['Κωδικός'] = res['Κωδικός'].astype(str).str.zfill(4)
    res = res.dropna(subset=['Βάση'])
    res['Βάση'] = pd.to_numeric(res['Βάση'], errors='coerce')
    res = res.dropna(subset=['Βάση'])
    res['Βάση'] = res['Βάση'].astype(int)
    res['Πρώτος'] = pd.to_numeric(res['Πρώτος'], errors='coerce').fillna(0).astype(int)
    res['Πρώτος'] = res['Πρώτος'].apply(lambda x: str(x) if x > 0 else "-")

    ebe_map = cache.get(field_str, {}).get('ebe', {})
    factors_map = cache.get(field_str, {}).get('factors', {})

    res['ΕΒΕ'] = res['Κωδικός'].map(ebe_map).apply(format_ebe)
    res['Συντελεστές'] = res['Κωδικός'].map(factors_map).fillna("-")
    res = res.sort_values(by='Βάση', ascending=False)

    # Navigation tabs HTML
    nav_tabs_html = '<div class="field-tabs">'
    for p_id, p_data in FIELDS_INFO.items():
        is_active = " active" if p_id == field_num else ""
        nav_tabs_html += f'<a href="{p_data["filename"]}" class="field-tab{is_active}">{p_data["short_name"]}</a>'
    nav_tabs_html += '</div>'

    html = f"""<!DOCTYPE html>
<html lang="el">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Βάσεις Σχολών - {f_info['num']}ο Επιστημονικό Πεδίο (2026)</title>
    <link href="https://fonts.googleapis.com/css2?family=Roboto:wght@400;500;600;700;900&display=swap" rel="stylesheet">
    <style id="page-style">
        @page {{
            size: A4 landscape;
            margin: 10mm 12mm 10mm 12mm;
        }}
    </style>
    <style>
        :root {{
            --primary: #0f274a;
            --primary-light: #1e3a8a;
            --secondary: #2563eb;
            --bg: #f8fafc;
            --surface: #ffffff;
            --text-main: #0f172a;
            --text-muted: #475569;
            --border: #e2e8f0;
            --ebe-color: #059669;
            --first-color: #d97706;
            --base-color: #1d4ed8;

            /* Default Font Presets (M) */
            --td-padding: 4px 8px;
            --th-padding: 9px 8px;
            --td-font-size: 0.85rem;
            --th-font-size: 0.82rem;
            --school-font-size: 0.88rem;
            --inst-font-size: 0.72rem;
            --base-font-size: 0.95rem;
            --code-font-size: 0.82rem;
            --sub-font-size: 0.82rem;
            --badge-font-size: 0.72rem;
        }}

        * {{
            box-sizing: border-box;
            -webkit-print-color-adjust: exact !important;
            print-color-adjust: exact !important;
        }}

        body {{
            font-family: 'Roboto', sans-serif;
            background-color: var(--bg);
            color: var(--text-main);
            margin: 0;
            padding: 24px 16px;
            display: flex;
            flex-direction: column;
            align-items: center;
        }}
        
        /* Toolbar */
        .toolbar {{
            width: 100%;
            max-width: 1400px;
            display: flex;
            justify-content: space-between;
            align-items: center;
            margin-bottom: 20px;
            gap: 12px;
            flex-wrap: wrap;
            background: #ffffff;
            padding: 12px 18px;
            border-radius: 12px;
            box-shadow: 0 2px 10px rgba(0,0,0,0.04);
            border: 1px solid var(--border);
        }}

        /* Field Navigation Tabs */
        .field-tabs {{
            display: flex;
            flex-wrap: wrap;
            gap: 6px;
            background: #f1f5f9;
            padding: 4px;
            border-radius: 8px;
        }}

        .field-tab {{
            text-decoration: none;
            color: var(--text-muted);
            font-size: 0.84rem;
            font-weight: 600;
            padding: 6px 12px;
            border-radius: 6px;
            transition: all 0.15s ease;
            white-space: nowrap;
        }}

        .field-tab:hover {{
            background: #e2e8f0;
            color: var(--text-main);
        }}

        .field-tab.active {{
            background: #1e3a8a;
            color: #ffffff !important;
            box-shadow: 0 1px 4px rgba(30, 58, 138, 0.25);
        }}

        .controls-group {{
            display: flex;
            align-items: center;
            gap: 14px;
            flex-wrap: wrap;
        }}

        .selector-box {{
            display: flex;
            align-items: center;
            gap: 6px;
            font-size: 0.84rem;
            font-weight: 600;
            color: var(--text-muted);
        }}

        .btn-group {{
            display: flex;
            background: #f1f5f9;
            padding: 3px;
            border-radius: 8px;
            gap: 3px;
        }}

        .toggle-btn {{
            border: none;
            background: transparent;
            padding: 5px 10px;
            border-radius: 6px;
            font-size: 0.80rem;
            font-weight: 600;
            color: var(--text-muted);
            cursor: pointer;
            transition: all 0.15s ease;
            white-space: nowrap;
        }}

        .toggle-btn.active {{
            background: #ffffff;
            color: var(--secondary);
            box-shadow: 0 1px 4px rgba(0,0,0,0.1);
        }}

        .btn {{
            color: white;
            border: none;
            padding: 7px 16px;
            border-radius: 8px;
            font-size: 0.88rem;
            font-weight: 600;
            cursor: pointer;
            display: inline-flex;
            align-items: center;
            gap: 6px;
            transition: all 0.2s;
        }}

        .print-btn {{
            background-color: #059669;
            box-shadow: 0 3px 6px rgba(5, 150, 105, 0.25);
        }}
        .print-btn:hover {{
            background-color: #047857;
            transform: translateY(-1px);
        }}

        #printable-area {{
            width: 100%;
            max-width: 1400px;
            display: flex;
            flex-direction: column;
            align-items: center;
        }}

        /* --- 1. MODERN COVER PAGE (ΕΞΩΦΥΛΛΟ) --- */
        .cover-page {{
            width: 100%;
            min-height: 820px;
            background: linear-gradient(145deg, #07152b 0%, #0f274a 50%, #1e3a8a 100%);
            border-radius: 16px;
            padding: 45px 50px;
            display: flex;
            flex-direction: column;
            justify-content: space-between;
            align-items: center;
            text-align: center;
            color: #ffffff;
            box-shadow: 0 15px 35px rgba(15, 23, 42, 0.2);
            margin-bottom: 30px;
            position: relative;
            overflow: hidden;
            border: 2px solid rgba(255, 255, 255, 0.1);
        }}

        .cover-page::before {{
            content: '';
            position: absolute;
            top: 0; left: 0; right: 0; bottom: 0;
            border: 2px solid rgba(255, 255, 255, 0.08);
            border-radius: 12px;
            margin: 12px;
            pointer-events: none;
        }}

        .cover-header {{
            display: flex;
            flex-direction: column;
            align-items: center;
            gap: 15px;
            z-index: 2;
        }}

        .cover-logo-box {{
            background: #ffffff;
            padding: 12px 28px;
            border-radius: 14px;
            box-shadow: 0 6px 20px rgba(0, 0, 0, 0.25);
            display: inline-flex;
            align-items: center;
            justify-content: center;
        }}

        .cover-logo-box img {{
            max-height: 65px;
            width: auto;
            display: block;
        }}

        .cover-tag {{
            background: rgba(255, 255, 255, 0.12);
            border: 1px solid rgba(255, 255, 255, 0.25);
            padding: 5px 16px;
            border-radius: 20px;
            font-size: 0.85rem;
            font-weight: 600;
            letter-spacing: 1.5px;
            text-transform: uppercase;
            color: #93c5fd;
        }}

        .cover-main {{
            display: flex;
            flex-direction: column;
            align-items: center;
            gap: 12px;
            z-index: 2;
            margin: 25px 0;
        }}

        .cover-exam-year {{
            font-size: 1.15rem;
            font-weight: 600;
            letter-spacing: 3px;
            text-transform: uppercase;
            color: #cbd5e1;
        }}

        .cover-title {{
            font-size: 3rem;
            font-weight: 900;
            letter-spacing: 1px;
            margin: 0;
            background: linear-gradient(180deg, #ffffff 0%, #e2e8f0 100%);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            text-shadow: 0 4px 20px rgba(0,0,0,0.3);
        }}

        .cover-field-badge {{
            background: linear-gradient(135deg, #2563eb 0%, #1d4ed8 100%);
            color: #ffffff;
            font-size: 1.45rem;
            font-weight: 800;
            padding: 10px 28px;
            border-radius: 50px;
            box-shadow: 0 8px 25px rgba(37, 99, 235, 0.35);
            letter-spacing: 1px;
            margin-top: 8px;
            border: 1px solid rgba(255,255,255,0.25);
        }}

        .cover-field-sub {{
            font-size: 1.25rem;
            font-weight: 600;
            color: #93c5fd;
            letter-spacing: 0.5px;
            margin-top: 6px;
            max-width: 800px;
        }}

        .cover-features {{
            display: flex;
            flex-wrap: wrap;
            justify-content: center;
            gap: 12px;
            margin-top: 25px;
        }}

        .cover-feature-pill {{
            background: rgba(255, 255, 255, 0.08);
            backdrop-filter: blur(8px);
            border: 1px solid rgba(255, 255, 255, 0.15);
            padding: 8px 16px;
            border-radius: 10px;
            font-size: 0.88rem;
            font-weight: 500;
            color: #f1f5f9;
        }}

        .cover-footer {{
            display: flex;
            flex-direction: column;
            align-items: center;
            gap: 6px;
            z-index: 2;
            border-top: 1px solid rgba(255, 255, 255, 0.15);
            padding-top: 18px;
            width: 100%;
            max-width: 700px;
        }}

        .cover-tutor-name {{
            font-size: 1.15rem;
            font-weight: 700;
            letter-spacing: 1px;
            color: #ffffff;
        }}

        .cover-contact {{
            font-size: 0.85rem;
            color: #94a3b8;
        }}

        /* --- 2. BLANK PAGE SEPARATOR (ΚΕΝΗ ΣΕΛΙΔΑ ΓΙΑ DUPLEX) --- */
        .blank-page-separator {{
            width: 100%;
            display: flex;
            align-items: center;
            justify-content: center;
            margin-bottom: 25px;
        }}

        .blank-page-note {{
            padding: 10px 20px;
            border: 1px dashed var(--border);
            border-radius: 8px;
            color: var(--text-muted);
            font-size: 0.82rem;
            font-weight: 500;
            background: #ffffff;
        }}

        /* --- 3. EXECUTIVE INNER HEADER --- */
        .header-section {{
            display: flex;
            align-items: center;
            justify-content: space-between;
            background: linear-gradient(135deg, #0b1a30 0%, #1e3a8a 100%);
            color: #ffffff;
            padding: 14px 24px;
            border-radius: 12px;
            box-shadow: 0 4px 16px rgba(15, 23, 42, 0.12);
            width: 100%;
            margin-bottom: 16px;
            gap: 16px;
        }}
        
        .logo-box {{
            background: #ffffff;
            padding: 6px 14px;
            border-radius: 8px;
            display: flex;
            align-items: center;
            justify-content: center;
            box-shadow: 0 2px 6px rgba(0,0,0,0.12);
        }}

        .logo-box img {{
            max-height: 42px;
            width: auto;
            display: block;
        }}

        .header-text {{
            text-align: right;
            flex: 1;
        }}

        .header-text h1 {{
            margin: 0;
            font-size: 1.4rem;
            font-weight: 700;
            letter-spacing: 0.3px;
            color: #ffffff;
        }}

        .header-text .subtitle {{
            font-size: 0.90rem;
            font-weight: 500;
            color: #93c5fd;
            margin-top: 3px;
        }}

        /* Table Design */
        .table-container {{
            width: 100%;
            background-color: var(--surface);
            border-radius: 12px;
            box-shadow: 0 2px 14px rgba(0, 0, 0, 0.05);
            overflow-x: auto;
            border: 1px solid var(--border);
        }}

        table {{
            width: 100%;
            border-collapse: collapse;
            text-align: left;
            min-width: 980px;
        }}

        /* Table Header: Dark Blue with White Letters */
        thead {{
            background-color: var(--primary);
            position: sticky;
            top: 0;
            z-index: 10;
        }}

        th {{
            background-color: #0f274a !important;
            color: #ffffff !important;
            padding: var(--th-padding);
            font-weight: 700;
            font-size: var(--th-font-size);
            letter-spacing: 0.3px;
            text-transform: uppercase;
            border-bottom: 2px solid #2563eb;
            white-space: nowrap;
            vertical-align: middle;
        }}

        .th-flex {{
            display: inline-flex;
            align-items: center;
            gap: 6px;
        }}

        .th-flex.center {{
            justify-content: center;
            width: 100%;
        }}

        /* Column SVG Icons */
        .col-icon {{
            width: 14px;
            height: 14px;
            display: inline-block;
            vertical-align: middle;
            flex-shrink: 0;
        }}

        .icon-tag       {{ color: #93c5fd; }}
        .icon-school    {{ color: #60a5fa; }}
        .icon-ebe       {{ color: #34d399; }}
        .icon-trophy    {{ color: #fbbf24; }}
        .icon-graduate  {{ color: #38bdf8; }}
        .icon-check     {{ color: #c084fc; }}
        .icon-book      {{ color: #f97316; }}

        /* Table Rows */
        td {{
            padding: var(--td-padding);
            border-bottom: 1px solid #f1f5f9;
            vertical-align: middle;
            font-size: var(--td-font-size);
            line-height: 1.20;
        }}
        
        tbody tr:nth-child(even) {{
            background-color: #f8fafc;
        }}
        tbody tr:hover {{
            background-color: #eff6ff !important;
        }}

        .center-col {{ text-align: center; }}
        .code-col   {{ width: 52px; color: var(--text-muted); font-weight: 600; text-align: center; font-size: var(--code-font-size); }}
        .base-col   {{ font-weight: 700; font-size: var(--base-font-size); color: var(--base-color); text-align: center; width: 75px; }}
        .first-col  {{ font-weight: 600; color: var(--first-color); text-align: center; width: 75px; font-size: var(--sub-font-size); }}
        .ebe-col    {{ font-weight: 700; text-align: center; color: var(--ebe-color); width: 65px; font-size: var(--sub-font-size); }}
        .ratio-col  {{ text-align: center; width: 85px; font-weight: 500; font-size: var(--sub-font-size); color: var(--text-muted); }}
        .factors-col{{ max-width: 250px; }}
        
        /* School Cell layout */
        .school-cell {{
            display: flex;
            flex-wrap: wrap;
            align-items: baseline;
            gap: 6px;
        }}
        .school-name {{
            font-weight: 600;
            color: var(--text-main);
            font-size: var(--school-font-size);
        }}
        .institution {{
            font-size: var(--inst-font-size);
            color: var(--text-muted);
            background-color: #e2e8f0;
            padding: 1px 6px;
            border-radius: 4px;
            font-weight: 500;
            white-space: nowrap;
        }}

        /* Weighting factors compact badges */
        .factors-container {{
            display: flex;
            flex-wrap: wrap;
            gap: 3px;
        }}
        .factor-badge {{
            background-color: #eff6ff;
            color: #1e40af;
            padding: 1px 5px;
            border-radius: 3px;
            font-size: var(--badge-font-size);
            font-weight: 600;
            white-space: nowrap;
            border: 1px solid #bfdbfe;
            line-height: 1.15;
        }}

        /* --- FONT SIZE PRESETS (DYNAMIC CLASSES APPLIED TO BODY) --- */
        body.font-xs {{
            --td-padding: 2px 4px;
            --th-padding: 5px 5px;
            --td-font-size: 0.70rem;
            --th-font-size: 0.70rem;
            --school-font-size: 0.73rem;
            --inst-font-size: 0.60rem;
            --base-font-size: 0.78rem;
            --code-font-size: 0.68rem;
            --sub-font-size: 0.68rem;
            --badge-font-size: 0.60rem;
        }}
        body.font-s {{
            --td-padding: 3px 6px;
            --th-padding: 7px 6px;
            --td-font-size: 0.78rem;
            --th-font-size: 0.76rem;
            --school-font-size: 0.80rem;
            --inst-font-size: 0.66rem;
            --base-font-size: 0.86rem;
            --code-font-size: 0.75rem;
            --sub-font-size: 0.75rem;
            --badge-font-size: 0.66rem;
        }}
        body.font-m {{
            --td-padding: 4px 8px;
            --th-padding: 9px 8px;
            --td-font-size: 0.85rem;
            --th-font-size: 0.82rem;
            --school-font-size: 0.88rem;
            --inst-font-size: 0.72rem;
            --base-font-size: 0.95rem;
            --code-font-size: 0.82rem;
            --sub-font-size: 0.82rem;
            --badge-font-size: 0.72rem;
        }}
        body.font-l {{
            --td-padding: 6px 10px;
            --th-padding: 10px 10px;
            --td-font-size: 0.94rem;
            --th-font-size: 0.88rem;
            --school-font-size: 0.98rem;
            --inst-font-size: 0.78rem;
            --base-font-size: 1.05rem;
            --code-font-size: 0.90rem;
            --sub-font-size: 0.90rem;
            --badge-font-size: 0.78rem;
        }}

        /* --- PRINT STYLES --- */
        @media print {{
            body {{
                background: white !important;
                padding: 0 !important;
                color: #000 !important;
            }}
            .no-print {{
                display: none !important;
            }}
            #printable-area {{
                width: 100% !important;
                max-width: 100% !important;
            }}
            
            /* Cover Page on Page 1 */
            .cover-page {{
                page-break-after: always !important;
                break-after: page !important;
                height: 100vh !important;
                min-height: 96% !important;
                box-shadow: none !important;
                border: 1px solid #1e3a8a !important;
                margin-bottom: 0 !important;
                padding: 40px !important;
            }}

            /* Blank Page on Page 2 */
            .blank-page-separator {{
                page-break-after: always !important;
                break-after: page !important;
                height: 100vh !important;
                display: block !important;
                margin: 0 !important;
                padding: 0 !important;
                visibility: hidden !important;
            }}

            /* Inner Header on Content Pages */
            .header-section {{
                padding: 8px 16px !important;
                margin-bottom: 8px !important;
                border-radius: 6px !important;
                box-shadow: none !important;
            }}
            .logo-box {{
                padding: 3px 8px !important;
            }}
            .logo-box img {{
                max-height: 32px !important;
            }}
            .header-text h1 {{
                font-size: 1.15rem !important;
            }}
            .header-text .subtitle {{
                font-size: 0.75rem !important;
            }}

            .table-container {{
                box-shadow: none !important;
                border: none !important;
                overflow: visible !important;
            }}
            table {{
                width: 100% !important;
                min-width: 100% !important;
                page-break-inside: auto;
            }}
            thead {{
                display: table-header-group !important;
            }}
            th {{
                background-color: #0f274a !important;
                color: #ffffff !important;
                padding: var(--th-padding) !important;
                font-size: var(--th-font-size) !important;
                border-bottom: 1.5px solid #2563eb !important;
            }}
            .col-icon {{
                width: 11px !important;
                height: 11px !important;
            }}
            tr {{
                page-break-inside: avoid !important;
                page-break-after: auto;
            }}
            td {{
                padding: var(--td-padding) !important;
                font-size: var(--td-font-size) !important;
                line-height: 1.15 !important;
            }}
            .school-name {{
                font-size: var(--school-font-size) !important;
            }}
            .institution {{
                font-size: var(--inst-font-size) !important;
            }}
            .base-col {{
                font-size: var(--base-font-size) !important;
            }}
            .first-col, .ebe-col, .code-col, .ratio-col {{
                font-size: var(--sub-font-size) !important;
            }}
            .factor-badge {{
                font-size: var(--badge-font-size) !important;
                padding: 0px 3px !important;
            }}
            tbody tr:nth-child(even) {{
                background-color: #f8fafc !important;
            }}
        }}
    </style>
</head>
<body class="paper-a4 font-m">

    <div class="toolbar no-print">
        {nav_tabs_html}

        <div class="controls-group">
            <div class="selector-box">
                <span>Χαρτί:</span>
                <div class="btn-group">
                    <button class="toggle-btn active" id="btn-a4" onclick="setPaperSize('A4')">A4 Οριζόντιο</button>
                    <button class="toggle-btn" id="btn-a4-port" onclick="setPaperSize('A4-port')">A4 Κατακόρυφο</button>
                    <button class="toggle-btn" id="btn-a5" onclick="setPaperSize('A5')">A5 Οριζόντιο</button>
                    <button class="toggle-btn" id="btn-a5-port" onclick="setPaperSize('A5-port')">A5 Κατακόρυφο</button>
                </div>
            </div>

            <div class="selector-box">
                <span>Γραμματοσειρά:</span>
                <div class="btn-group">
                    <button class="toggle-btn" id="f-xs" onclick="setFontSize('xs')">XS</button>
                    <button class="toggle-btn" id="f-s" onclick="setFontSize('s')">S</button>
                    <button class="toggle-btn active" id="f-m" onclick="setFontSize('m')">M</button>
                    <button class="toggle-btn" id="f-l" onclick="setFontSize('l')">L</button>
                </div>
            </div>

            <button class="btn print-btn" onclick="window.print()">
                <svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><polyline points="6 9 6 2 18 2 18 9"></polyline><path d="M6 18H4a2 2 0 0 1-2-2v-5a2 2 0 0 1 2-2h16a2 2 0 0 1 2 2v5a2 2 0 0 1-2 2h-2"></path><rect x="6" y="14" width="12" height="8"></rect></svg>
                Εκτύπωση / PDF
            </button>
        </div>
    </div>

    <div id="printable-area">
        
        <!-- 1. ΜΟΝΤΕΡΝΟ ΕΞΩΦΥΛΛΟ (PAGE 1) -->
        <div class="cover-page">
            <div class="cover-header">
                <div class="cover-logo-box">
                    <img src="Neo_logo.svg" alt="Φροντιστήριο Φιλομάθεια">
                </div>
                <div class="cover-tag">Επίσημο Ενημερωτικό Έντυπο</div>
            </div>

            <div class="cover-main">
                <div class="cover-exam-year">Πανελλαδικές Εξετάσεις 2026</div>
                <h1 class="cover-title">ΒΑΣΕΙΣ ΕΙΣΑΓΩΓΗΣ</h1>
                <div class="cover-field-badge">{f_info['pedio_title']}</div>
                <div class="cover-field-sub">{f_info['pedio_subtitle']}</div>

                <div class="cover-features">
                    <span class="cover-feature-pill">✓ ΓΕΛ Γενική Σειρά Ημερησίων</span>
                    <span class="cover-feature-pill">✓ Ελάχιστη Βάση Εισαγωγής (ΕΒΕ)</span>
                    <span class="cover-feature-pill">✓ Συντελεστές Βαρύτητας Μαθημάτων</span>
                    <span class="cover-feature-pill">✓ Μόρια Πρώτου &amp; Βάση</span>
                    <span class="cover-feature-pill">✓ Επιτυχόντες &amp; Θέσεις</span>
                </div>
            </div>

            <div class="cover-footer">
                <div class="cover-tutor-name">ΦΡΟΝΤΙΣΤΗΡΙΟ ΦΙΛΟΜΑΘΕΙΑ</div>
                <div class="cover-contact">Υπεύθυνη Προετοιμασία Πανελλαδικών Εξετάσεων • 693 232 7283 - 695 505 8444</div>
            </div>
        </div>

        <!-- 2. ΚΕΝΗ ΣΕΛΙΔΑ ΓΙΑ ΔΙΠΛΗ ΟΨΗ (PAGE 2) -->
        <div class="blank-page-separator">
            <div class="blank-page-note no-print">
                📄 [ Σημείωση: Κενή σελίδα για εκτύπωση διπλής όψης (Duplex). Δεν εκτυπώνεται κείμενο. ]
            </div>
        </div>

        <!-- 3. ΚΕΦΑΛΙΔΑ ΠΕΡΙΕΧΟΜΕΝΟΥ (PAGE 3+) -->
        <div class="header-section">
            <div class="logo-box">
                <img src="Neo_logo.svg" alt="Φροντιστήριο Φιλομάθεια">
            </div>
            <div class="header-text">
                <h1>Βάσεις Σχολών 2026</h1>
                <div class="subtitle">{f_info['name']}</div>
            </div>
        </div>

        <!-- ΠΙΝΑΚΑΣ ΔΕΔΟΜΕΝΩΝ -->
        <div class="table-container">
            <table>
                <thead>
                    <tr>
                        <th class="code-col">
                            <span class="th-flex center">
                                <svg class="col-icon icon-tag" viewBox="0 0 448 512"><path fill="currentColor" d="M0 80V229.5c0 17 6.7 33.3 18.7 45.3l176 176c25 25 65.5 25 90.5 0L418.7 317.3c25-25 25-65.5 0-90.5l-176-176c-12-12-28.3-18.7-45.3-18.7H48C21.5 32 0 53.5 0 80zm112 32a32 32 0 1 1 0 64 32 32 0 1 1 0-64z"/></svg>
                                Κωδ.
                            </span>
                        </th>
                        <th>
                            <span class="th-flex">
                                <svg class="col-icon icon-school" viewBox="0 0 640 512"><path fill="currentColor" d="M337.8 5.4C327-1.8 313-1.8 302.2 5.4L166.3 96H48C21.5 96 0 117.5 0 144V464c0 26.5 21.5 48 48 48H592c26.5 0 48-21.5 48-48V144c0-26.5-21.5-48-48-48H473.7L337.8 5.4zM256 416c0-35.3 28.7-64 64-64s64 28.7 64 64v96H256V416zM96 192h32c8.8 0 16 7.2 16 16v64c0 8.8-7.2 16-16 16H96c-8.8 0-16-7.2-16-16V208c0-8.8 7.2-16 16-16zm400 16c0-8.8 7.2-16 16-16h32c8.8 0 16 7.2 16 16v64c0 8.8-7.2 16-16 16H512c-8.8 0-16-7.2-16-16V208zM96 320h32c8.8 0 16 7.2 16 16v64c0 8.8-7.2 16-16 16H96c-8.8 0-16-7.2-16-16V336c0-8.8 7.2-16 16-16zm400 16c0-8.8 7.2-16 16-16h32c8.8 0 16 7.2 16 16v64c0 8.8-7.2 16-16 16H512c-8.8 0-16-7.2-16-16V336zM232 176a88 88 0 1 1 176 0 88 88 0 1 1 -176 0zm88-48c-8.8 0-16 7.2-16 16v32c0 8.8 7.2 16 16 16h32c8.8 0 16-7.2 16-16s-7.2-16-16-16H336V144c0-8.8-7.2-16-16-16z"/></svg>
                                Σχολή &amp; Ίδρυμα
                            </span>
                        </th>
                        <th class="ebe-col">
                            <span class="th-flex center">
                                <svg class="col-icon icon-ebe" viewBox="0 0 448 512"><path fill="currentColor" d="M96 0C43 0 0 43 0 96V416c0 53 43 96 96 96H384h32c17.7 0 32-14.3 32-32s-14.3-32-32-32V384c17.7 0 32-14.3 32-32V32c0-17.7-14.3-32-32-32H384 96zm0 384H352v64H96c-17.7 0-32-14.3-32-32s14.3-32 32-32zm32-240c0-8.8 7.2-16 16-16H336c8.8 0 16 7.2 16 16s-7.2 16-16 16H144c-8.8 0-16-7.2-16-16zm16 48H336c8.8 0 16 7.2 16 16s-7.2 16-16 16H144c-8.8 0-16-7.2-16-16s7.2-16 16-16z"/></svg>
                                ΕΒΕ
                            </span>
                        </th>
                        <th class="first-col">
                            <span class="th-flex center">
                                <svg class="col-icon icon-trophy" viewBox="0 0 576 512"><path fill="currentColor" d="M400 0H176c-26.5 0-48.1 21.8-47.1 48.2c.2 5.3 .4 10.6 .7 15.8H24C10.7 64 0 74.7 0 88c0 92.6 33.5 157 78.5 200.7c44.3 43.1 98.3 64.8 138.1 75.8c23.4 6.5 39.4 26 39.4 45.6c0 20.9-17 37.9-37.9 37.9H192c-17.7 0-32 14.3-32 32s14.3 32 32 32H384c17.7 0 32-14.3 32-32s-14.3-32-32-32H357.9C337 448 320 431 320 410.1c0-19.6 15.9-39.2 39.4-45.6c39.9-11 93.9-32.7 138.2-75.8C542.5 245 576 180.6 576 88c0-13.3-10.7-24-24-24H446.4c.3-5.2 .5-10.4 .7-15.8C448.1 21.8 426.5 0 400 0zM48.9 112h84.4c9.1 90.1 29.2 150.3 51.9 190.6c-24.9-11-50.8-26.5-73.2-48.3c-32-31.1-58-76-63-142.3zM464.1 254.3c-22.4 21.8-48.3 37.3-73.2 48.3c22.7-40.3 42.8-100.5 51.9-190.6h84.4c-5.1 66.3-31.1 111.2-63 142.3z"/></svg>
                                Πρώτος
                            </span>
                        </th>
                        <th class="base-col">
                            <span class="th-flex center">
                                <svg class="col-icon icon-graduate" viewBox="0 0 448 512"><path fill="currentColor" d="M219.3 .5c3.1-.6 6.3-.6 9.4 0l200 40C439.9 42.7 448 52.6 448 64s-8.1 21.3-19.3 23.5L352 102.9V160c0 70.7-57.3 128-128 128s-128-57.3-128-128V102.9L48 93.3v65.1l15.7 78.4c.9 4.7-.3 9.6-3.3 13.3s-7.6 5.9-12.4 5.9H16c-4.8 0-9.3-2.1-12.4-5.9s-4.3-8.6-3.3-13.3L16 158.4V86.6C6.5 83.3 0 74.3 0 64C0 52.6 8.1 42.7 19.3 40.5l200-40zM111.9 327.7c10.5-3.4 21.8 .4 29.4 8.5l71 75.5c6.3 6.7 17 6.7 23.3 0l71-75.5c7.6-8.1 18.9-11.9 29.4-8.5C401 348.6 448 409.4 448 481.3c0 17-13.8 30.7-30.7 30.7H30.7C13.8 512 0 498.2 0 481.3c0-71.9 47-132.7 111.9-153.6z"/></svg>
                                Βάση
                            </span>
                        </th>
                        <th class="ratio-col">
                            <span class="th-flex center">
                                <svg class="col-icon icon-check" viewBox="0 0 640 512"><path fill="currentColor" d="M96 128a128 128 0 1 1 256 0A128 128 0 1 1 96 128zM0 482.3C0 383.8 79.8 304 178.3 304h91.4C368.2 304 448 383.8 448 482.3c0 16.4-13.3 29.7-29.7 29.7H29.7C13.3 512 0 498.7 0 482.3zM625 177L497 305c-9.4 9.4-24.6 9.4-33.9 0l-64-64c-9.4-9.4-9.4-24.6 0-33.9s24.6-9.4 33.9 0l47 47L591 143c9.4-9.4 24.6-9.4 33.9 0s9.4 24.6 0 33.9z"/></svg>
                                Επιτ. / Θέσεις
                            </span>
                        </th>
                        <th class="factors-col">
                            <span class="th-flex">
                                <svg class="col-icon icon-book" viewBox="0 0 448 512"><path fill="currentColor" d="M96 0C43 0 0 43 0 96V416c0 53 43 96 96 96H384h32c17.7 0 32-14.3 32-32s-14.3-32-32-32V384c17.7 0 32-14.3 32-32V32c0-17.7-14.3-32-32-32H384 96zm0 384H352v64H96c-17.7 0-32-14.3-32-32s14.3-32 32-32zm32-240c0-8.8 7.2-16 16-16H336c8.8 0 16 7.2 16 16s-7.2 16-16 16H144c-8.8 0-16-7.2-16-16zm16 48H336c8.8 0 16 7.2 16 16s-7.2 16-16 16H144c-8.8 0-16-7.2-16-16s7.2-16 16-16z"/></svg>
                                Συντελεστές Βαρύτητας
                            </span>
                        </th>
                    </tr>
                </thead>
                <tbody>
"""

    for _, row in res.iterrows():
        epit = row['Επιτυχόντες'] if pd.notna(row['Επιτυχόντες']) else "-"
        thes = row['Θέσεις'] if pd.notna(row['Θέσεις']) else "-"
        ratio = f"{epit} / {thes}"
        html += f"""                    <tr>
                        <td class="code-col">{row['Κωδικός']}</td>
                        <td>
                            <div class="school-cell">
                                <span class="school-name">{row['Σχολή']}</span>
                                <span class="institution">{row['Ίδρυμα']}</span>
                            </div>
                        </td>
                        <td class="ebe-col">{row['ΕΒΕ']}</td>
                        <td class="first-col">{row['Πρώτος']}</td>
                        <td class="base-col">{row['Βάση']}</td>
                        <td class="ratio-col">{ratio}</td>
                        <td class="factors-col">{row['Συντελεστές']}</td>
                    </tr>
"""

    html += """                </tbody>
            </table>
        </div>
    </div>

    <script>
    let currentPaper = 'A4';
    let currentFont = 'm';

    function setPaperSize(size) {
        currentPaper = size;
        try {
            localStorage.setItem('filomatheia_bases_paper_size', size);
        } catch(e) {}

        document.querySelectorAll('.selector-box:first-child .toggle-btn').forEach(btn => btn.classList.remove('active'));
        const styleEl = document.getElementById('page-style');
        
        document.body.classList.remove('paper-a4', 'paper-a4-port', 'paper-a5', 'paper-a5-port');

        const btnMap = {
            'A4': 'btn-a4',
            'A4-port': 'btn-a4-port',
            'A5': 'btn-a5',
            'A5-port': 'btn-a5-port'
        };
        const targetBtn = document.getElementById(btnMap[size]);
        if (targetBtn) targetBtn.classList.add('active');

        if (size === 'A4') {
            document.body.classList.add('paper-a4');
            styleEl.innerHTML = `@page { size: A4 landscape; margin: 10mm 12mm 10mm 12mm; }`;
        } else if (size === 'A4-port') {
            document.body.classList.add('paper-a4-port');
            styleEl.innerHTML = `@page { size: A4 portrait; margin: 12mm 12mm 12mm 12mm; }`;
        } else if (size === 'A5') {
            document.body.classList.add('paper-a5');
            styleEl.innerHTML = `@page { size: A5 landscape; margin: 8mm 8mm 8mm 8mm; }`;
        } else if (size === 'A5-port') {
            document.body.classList.add('paper-a5-port');
            styleEl.innerHTML = `@page { size: A5 portrait; margin: 8mm 8mm 8mm 8mm; }`;
        }
    }

    function setFontSize(size) {
        currentFont = size;
        try {
            localStorage.setItem('filomatheia_bases_font_size', size);
        } catch(e) {}

        document.querySelectorAll('.selector-box:nth-child(2) .toggle-btn').forEach(btn => btn.classList.remove('active'));
        document.body.classList.remove('font-xs', 'font-s', 'font-m', 'font-l');
        
        const targetBtn = document.getElementById('f-' + size);
        if (targetBtn) targetBtn.classList.add('active');
        document.body.classList.add('font-' + size);
    }

    // Auto-restore saved preferences across pages
    window.addEventListener('DOMContentLoaded', () => {
        try {
            const savedFont = localStorage.getItem('filomatheia_bases_font_size');
            if (savedFont && ['xs', 's', 'm', 'l'].includes(savedFont)) {
                setFontSize(savedFont);
            }
            const savedPaper = localStorage.getItem('filomatheia_bases_paper_size');
            if (savedPaper && ['A4', 'A4-port', 'A5', 'A5-port'].includes(savedPaper)) {
                setPaperSize(savedPaper);
            }
        } catch(e) {}
    });
    </script>
</body>
</html>
"""

    out_path = f"/home/spyros/Μαθηματικά/Φροντιστήριο ΦΙΛΟΜΑΘΕΙΑ/Φυλλάδιο Βάσεων/{f_info['filename']}"
    with open(out_path, 'w', encoding='utf-8') as f:
        f.write(html)
    print(f"Generated {f_info['filename']} with {len(res)} schools.")

# Generate for all 4 fields
for p in [1, 2, 3, 4]:
    generate_field_html(p)

print("All HTML files regenerated with full font persistence & direct print preservation!")
