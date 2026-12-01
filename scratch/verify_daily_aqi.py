import os
import pandas as pd
import numpy as np

fpath = os.path.join('Dataset', '2021_2023_DAILY_AQI.csv')
df = pd.read_csv(fpath, low_memory=False)

print('=== 1. SHAPE & MEMORY ===')
print(f'Total Rows   : {len(df):,}')
print(f'Total Columns: {len(df.columns)}')
print(f'Memory Usage : {df.memory_usage(deep=True).sum() / (1024**2):.2f} MB')

print('\n=== 2. COLUMN DATA TYPES & MISSING VALUES ===')
for col in df.columns:
    null_cnt = df[col].isnull().sum()
    null_pct = (null_cnt / len(df)) * 100
    print(f'  {col:<18} | Dtype: {str(df[col].dtype):<10} | Nulls: {null_cnt:,} ({null_pct:.2f}%)')

print('\n=== 3. STATE BREAKDOWN ===')
print(df['State Name'].value_counts())

print('\n=== 4. PARAMETER BREAKDOWN ===')
print(df['Parameter Name'].value_counts())

print('\n=== 5. SAMPLE DURATION BREAKDOWN ===')
print(df['Sample Duration'].value_counts())

print('\n=== 6. DATE RANGE & VALIDATION ===')
print('Min Date:', df['Date Local'].min())
print('Max Date:', df['Date Local'].max())
print('Unique Dates count:', df['Date Local'].nunique())

print('\n=== 7. NUMERICAL SUMMARY STATISTICS ===')
num_cols = ['Arithmetic Mean', '1st Max Value', '1st Max Hour', 'AQI']
print(df[num_cols].describe().round(3))

print('\n=== 8. CHECK FOR NEGATIVE / INVALID CONCENTRATIONS / AQI ===')
print('Negative Arithmetic Mean:', (df['Arithmetic Mean'] < 0).sum())
print('Negative 1st Max Value  :', (df['1st Max Value'] < 0).sum())
print('Negative AQI            :', (df['AQI'] < 0).sum())
print('Max Hour > 23           :', (df['1st Max Hour'] > 23).sum())
print('Max Hour < 0            :', (df['1st Max Hour'] < 0).sum())

print('\n=== 9. PARAMETER-WISE SUMMARY ===')
for p in df['Parameter Name'].unique():
    sub = df[df['Parameter Name'] == p]
    print(f'--- {p} (n={len(sub):,}) ---')
    print(sub[['Arithmetic Mean', '1st Max Value', 'AQI']].describe().round(3).loc[['min', 'mean', '50%', 'max']])
