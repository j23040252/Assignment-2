import json
import io
import sys
from contextlib import redirect_stdout, redirect_stderr
import matplotlib
matplotlib.use('Agg')

nb_path = 'AQI_2021_2023.ipynb'
with open(nb_path, encoding='utf-8') as f:
    nb = json.load(f)

global_env = {}
exec_count = 1

for idx, cell in enumerate(nb['cells']):
    if cell['cell_type'] == 'code':
        source = ''.join(cell['source'])
        # Strip ipython magic commands like %matplotlib inline
        clean_lines = []
        for line in source.split('\n'):
            if line.strip().startswith('%'):
                clean_lines.append('# ' + line)
            else:
                clean_lines.append(line)
        clean_code = '\n'.join(clean_lines)
        
        stdout_capture = io.StringIO()
        stderr_capture = io.StringIO()
        
        print(f'Executing Code Cell {idx}...')
        try:
            with redirect_stdout(stdout_capture), redirect_stderr(stderr_capture):
                exec(clean_code, global_env)
            
            out_text = stdout_capture.getvalue()
            cell['execution_count'] = exec_count
            cell['outputs'] = []
            if out_text:
                cell['outputs'].append({
                    "name": "stdout",
                    "output_type": "stream",
                    "text": out_text.splitlines(keepends=True)
                })
            exec_count += 1
            print(f'  Cell {idx} succeeded. Output lines: {len(out_text.splitlines())}')
        except Exception as e:
            print(f'  Error in Cell {idx}: {e}')
            raise

with open(nb_path, 'w', encoding='utf-8') as f:
    json.dump(nb, f, indent=1)

print('All code cells executed and outputs saved successfully into AQI_2021_2023.ipynb!')
