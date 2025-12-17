import pandas as pd
import numpy as np

df = pd.read_csv('day1/template.txt',header=None,names=['input'])

df['direction'] = df['input'].str[0]
df['value'] = df['input'].str[1:]

# del df['direction']
print(df)

dial_init = 50
value = dial_init
password = 0
for i, val in enumerate(df['value']):
    if df['direction'][i]=='R':
        sign = 1
    else:
        sign = -1
    value += (sign*int(val))
    value = value%100
    # print(value)
    if value==0:
        password+=1
print(password)