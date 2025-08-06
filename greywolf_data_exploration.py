# -*- coding: utf-8 -*-
"""
Created on Mon Jan  2 14:02:10 2023

@author: Tyler

data exploration of grey wolves in alberta 2013 - 2014
"""

import os
import sys
import pandas as pd
    
    
dirpath = "G:\Brown\CLPS1191_wintersession\Module6_final\GreyWolf"
cpath = dirpath + "\Boutin Alberta Grey Wolf (1).csv"
ref_cpath = dirpath + "\Boutin Alberta Grey Wolf-reference-data.csv"

if not os.path.exists(ref_cpath):
    sys.exit(1)
    
    
df = pd.read_csv(ref_cpath)

# print(df)
# print(df['study-site'])
# print(set(df['study-site']))

pack_dict = {'Nan': [],
             'Ells Pack': [],
             'Horizon Pack': [],
             'North Pack': [],
             'Steepbank Pack': [],
             'Grand Rapids Pack': [],
             'Clearwater Pack': [],
             'South Athabasca Pack': [],
             'McLelland Pack': [],
             'McKay Pack': [],
             'Frostbite Pack': [],
             'City Pack': []
             }

for i in range(df.shape[0]):
    arow = df.iloc[i]
    arow_nans = arow.isna()
    if arow_nans['study-site']:
        pack_dict['Nan'].append(arow['animal-id'])
    else:
        pack_dict[arow['study-site']].append(arow['animal-id'])
        
print(pack_dict)