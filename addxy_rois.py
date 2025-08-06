# -*- coding: utf-8 -*-
"""
Created on Mon Jan 16 00:25:58 2023

@author: Tyler
"""

import os
import sys
import pandas as pd
import numpy as np
from glob import glob

parent_dir = 'G:\\Brown\\CLPS1191_wintersession\\Module6_final\\GreyWolf\\'
pack_area_dir = parent_dir + 'TestWolfPackTerritories\\'
path = pack_area_dir + 'North_Pack_Area_Coordinates.csv'
out = pack_area_dir + 'North_Pack_Area_Coordinates2.csv'

# roi_df = pd.read_csv(path)

# lats = []
# longs = []
# for i in range(roi_df.shape[0]):
#     acoord = roi_df['Coordinate'].iloc[i]
#     pair = acoord.split()
#     lats.append(np.float(pair[0]))
#     longs.append(np.float(pair[1]))
    
# roi_df['lat'] = lats
# roi_df['long'] = longs

# roi_df.to_csv(out, index=True)


orig_dir = parent_dir + 'WolfPackTerritories\\'
new_dir = parent_dir + 'WolfPackTerritories2\\'

orig_csvs = glob(orig_dir + '*.csv')
new_csvs = glob(new_dir + '*.csv')

for acsv in orig_csvs:
    cname = os.path.basename(acsv)
    split_cname = cname.split('.')
    newname = split_cname[0] + '2.' + split_cname[1]
    
    new_csv = new_dir + newname
    
    orig_df = pd.read_csv(acsv)
    new_df = pd.read_csv(new_csv)
    
    adf = orig_df.loc[orig_df['Coordinate'] == new_df['Coordinate']]
    if adf.shape[0] != orig_df.shape[0]:
        print('{}, {}'.format(adf.shape[0], new_df.shape[0]))