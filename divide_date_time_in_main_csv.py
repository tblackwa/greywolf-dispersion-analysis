# -*- coding: utf-8 -*-
"""
Created on Mon Jan 16 15:16:37 2023

@author: Tyler
"""

import os
import sys
import pandas as pd

main_csv = 'G:\\\Brown\\CLPS1191_wintersession\\Module6_final\\GreyWolf\\Boutin Alberta Grey Wolf.csv'
diff_csv = 'G:\\Brown\\CLPS1191_wintersession\\Module6_final\\GreyWolf\\TestWolfData\\Boutin Alberta Grey Wolf2.csv'

diff_df = pd.read_csv(diff_csv)
main_df = pd.read_csv(main_csv)

dates = []
# for i in range(main_df.shape[0]):
#     dtime = main_df['timestamp'].iloc[i]
#     split_dtime = dtime.split()
#     dates.append(split_dtime[0])
    
# main_df['date'] = dates
main_df.rename(columns={'location-long': 'long', 'location-lat': 'lat'}, inplace=True)

main_df.to_csv(main_csv, index=False)

# print(main_df)
# print(main_df.columns)

# main_df = pd.read_csv(main_csv)

# print(main_df['timestamp'])
# print(main_df.columns)
# print(diff_df['timestamp'])