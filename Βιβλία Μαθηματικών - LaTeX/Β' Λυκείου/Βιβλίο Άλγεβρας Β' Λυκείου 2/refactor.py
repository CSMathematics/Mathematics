import glob
import re

stop_commands = [r'\Orismos', r'\Thewrhma', r'\Paradeigma', r'\begin{Methodos}', r'\section', r'\newpage', r'\orismoi', r'\thewrhmata', r'\Lymena', r'\Alyta', r'\begin{center}', r'\end{document}', r'\noindent', r'\textbf{Απόδειξη}', r'\vspace', r'\Porisma', r'\Protasi']

for f in glob.glob('*/*.tex'):
    with open(f, 'r') as file:
        lines = file.read().split('\n')
        
    in_block = False
    block_type = ''
    start_line = 0
    end_line = 0
    
    blocks = []
    
    for i, line in enumerate(lines):
        m_orismos = re.search(r'\\Orismos\{(.*?)\}', line)
        m_thewrhma = re.search(r'\\Thewrhma\{(.*?)\}', line)
        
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

    blocks.sort(key=lambda x: x[0], reverse=True)
    
    for start, end, btype in blocks:
        line_start = lines[start]
        if btype == 'orismos':
            lines[start] = re.sub(r'\\Orismos\{(.*?)\}', r'\\begin{orismos}{\1}', line_start)
        else:
            lines[start] = re.sub(r'\\Thewrhma\{(.*?)\}', r'\\begin{thewrhma}{\1}', line_start)
            
        actual_end = end
        while actual_end > start and (lines[actual_end].strip() == '' or lines[actual_end].strip() == '\\\\'):
            lines.pop(actual_end)
            actual_end -= 1
            
        if lines[actual_end].endswith('\\\\'):
            lines[actual_end] = lines[actual_end][:-2].rstrip()
            
        lines.insert(actual_end + 1, f'\\end{{{btype}}}')

    with open(f, 'w') as file:
        file.write('\n'.join(lines))
