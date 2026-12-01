import json

with open('AQI_2021_2023.ipynb', encoding='utf-8') as f:
    nb = json.load(f)

with open('scratch/full_aqi_cells.txt', 'w', encoding='utf-8') as out:
    for i, c in enumerate(nb['cells']):
        out.write(f'*** CELL {i} ({c["cell_type"]}) ***\n')
        out.write(''.join(c['source']))
        out.write('\n' + '='*60 + '\n\n')

print('Dumped', len(nb['cells']), 'cells.')
