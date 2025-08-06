# -*- coding: utf-8 -*-
"""
Created on Fri Jan  6 00:27:53 2023

@author: Tyler F. Blackwater
"""

import pandas as pd
import numpy as np
from shapely.geometry import Point
from shapely.geometry.polygon import Polygon

def test_point_contains():
    csv_dir = 'G:\\Brown\\CLPS1191_wintersession\\Module6_final\\GreyWolf\\'
    csv_file = csv_dir + '32267\\wid-32267.csv'
    ref_file = csv_dir + 'Boutin Alberta Grey Wolf-reference-data.csv'
    roi_file = csv_dir + '32367_ROI_coord_test.csv'
    
    roi_df = pd.read_csv(roi_file)
    print(roi_df)
    
    coords_vect = np.column_stack((roi_df['long'], roi_df['lat']))
    for i in range(coords_vect.shape[0]):
        for j in range(coords_vect.shape[1]):
            coords_vect[i][j] = coords_vect[i][j].strip('\u200e')
                
    coords_vect = coords_vect.astype(np.float)
    print(coords_vect)

    polygon = Polygon(coords_vect)
    
    
    wid_df = pd.read_csv(csv_file)
    for i in range(wid_df.shape[0]):
        point = Point(wid_df['long'].iloc[i], wid_df['lat'].iloc[i])
        
        if not polygon.contains(point):
            print(point)
        
        
test_point_contains()