import json
import os
import io
import sys
import base64
import contextlib
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import pandas as pd
import numpy as np
import seaborn as sns

def execute_notebook():
    nb_path = 'data_processing_2021_2023.ipynb'
    with open(nb_path, 'r', encoding='utf-8') as f:
        nb = json.load(f)

    # Execution namespace
    ns = {}

    for i, cell in enumerate(nb['cells']):
        if cell['cell_type'] == 'code':
            code = ''.join(cell['source'])
            # Filter out ipython magic like %matplotlib inline for standard exec
            exec_code = '\n'.join([line for line in code.split('\n') if not line.strip().startswith('%')])
            
            output_list = []
            stdout_io = io.StringIO()
            
            plt.close('all')
            try:
                with contextlib.redirect_stdout(stdout_io), contextlib.redirect_stderr(stdout_io):
                    exec(exec_code, ns)
                
                out_text = stdout_io.getvalue()
                if out_text:
                    output_list.append({
                        "name": "stdout",
                        "output_type": "stream",
                        "text": [out_text]
                    })
                
                # Check if a matplotlib figure was generated
                figs = [plt.figure(n) for n in plt.get_fignums()]
                for fig in figs:
                    buf = io.BytesIO()
                    fig.savefig(buf, format='png', bbox_inches='tight', dpi=100)
                    buf.seek(0)
                    img_b64 = base64.b64encode(buf.read()).decode('utf-8')
                    output_list.append({
                        "data": {
                            "image/png": img_b64,
                            "text/plain": ["<Figure size ...>"]
                        },
                        "metadata": {},
                        "output_type": "display_data"
                    })
                plt.close('all')
                
                cell['outputs'] = output_list
                cell['execution_count'] = i + 1
                print(f"Cell {i} executed successfully!")
            except Exception as e:
                print(f"Cell {i} error: {e}")
                err_text = stdout_io.getvalue() + '\n' + str(e)
                cell['outputs'] = [{
                    "name": "stderr",
                    "output_type": "stream",
                    "text": [err_text]
                }]
                cell['execution_count'] = i + 1

    with open(nb_path, 'w', encoding='utf-8') as f:
        json.dump(nb, f, indent=1)
    print(f"All code cells in {nb_path} executed and outputs recorded successfully!")

if __name__ == '__main__':
    execute_notebook()
