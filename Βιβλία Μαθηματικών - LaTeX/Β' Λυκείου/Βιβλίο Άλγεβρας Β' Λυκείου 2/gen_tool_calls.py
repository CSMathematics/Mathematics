import re
import glob
import json

stop_commands = [r'\Orismos', r'\Thewrhma', r'\Paradeigma', r'\begin{Methodos}', r'\section', r'\newpage', r'\orismoi', r'\thewrhmata', r'\Lymena', r'\Alyta', r'\begin{center}', r'\end{document}', r'\noindent', r'\textbf{Απόδειξη}', r'\vspace', r'\Porisma', r'\Protasi']

calls = []

for f in glob.glob('*/*.tex'):
    with open(f, 'r') as file:
        lines = file.read().split('\n')
        
    in_block = False
    block_type = ''
    start_line = 0
    blocks = []
    
    for i, line in enumerate(lines):
        m_orismos = re.search(r'^\\Orismos\{(.*?)\}', line)
        m_thewrhma = re.search(r'^\\Thewrhma\{(.*?)\}', line)
        
        if m_orismos or m_thewrhma:
            if in_block:
                blocks.append((start_line, i-1, block_type))
            in_block = True
            block_type = 'orismos' if m_orismos else 'thewrhma'
            start_line = i
            continue
            
        if in_block:
            stop = False
            for cmd in stop_commands:
                if cmd in line and not line.strip().startswith('%'):
                    stop = True
                    break
            if stop:
                blocks.append((start_line, i-1, block_type))
                in_block = False

    if in_block:
        blocks.append((start_line, len(lines)-1, block_type))

    if not blocks:
        continue
        
    chunks = []
    for start, end, btype in blocks:
        actual_end = end
        while actual_end > start and (lines[actual_end].strip() == '' or lines[actual_end].strip() == '\\\\'):
            actual_end -= 1
            
        target_text = '\n'.join(lines[start:actual_end+1])
        
        rep_lines = list(lines[start:actual_end+1])
        if btype == 'orismos':
            rep_lines[0] = re.sub(r'^\\Orismos\{(.*?)\}', r'\\begin{orismos}{\1}', rep_lines[0])
        else:
            rep_lines[0] = re.sub(r'^\\Thewrhma\{(.*?)\}', r'\\begin{thewrhma}{\1}', rep_lines[0])
            
        if rep_lines[-1].endswith('\\\\'):
            rep_lines[-1] = rep_lines[-1][:-2].rstrip()
        rep_lines.append(f'\\end{{{btype}}}')
        rep_text = '\n'.join(rep_lines)
        
        chunks.append({
            "AllowMultiple": False,
            "TargetContent": target_text,
            "ReplacementContent": rep_text,
            "StartLine": start + 1,
            "EndLine": actual_end + 1
        })
        
    calls.append({
        "TargetFile": f"/home/spyros/Μαθηματικά/Βιβλία Μαθηματικών - LaTeX/Β' Λυκείου/Βιβλίο Άλγεβρας Β' Λυκείου 2/{f}",
        "Instruction": "Convert Orismos and Thewrhma to environments",
        "Description": "Replacing macro calls with begin/end environments",
        "ReplacementChunks": chunks
    })

with open('/tmp/tool_calls.json', 'w') as out:
    json.dump(calls, out)
