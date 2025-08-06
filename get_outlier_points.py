# -*- coding: utf-8 -*-
"""
Created on Fri Jan 13 19:43:47 2023

@author: Tyler F. Blackwater

Identifies all outlier points outside of a given vector of coordinates.
The vector of coordinates represent a wolf pack territory.
Gets only the wolf data from those packs and finds the outlier points.
"""

import os
import sys
import numpy as np
import pandas as pd
from glob import glob
from shapely.geometry import Point
from shapely.geometry.polygon import Polygon

class FILE_CHECKER:
    def __init__(self, csv_dir, roi_dir, refcsv_path, out_dir):
        self.check_directory_path(csv_dir)
        self.check_directory_path(roi_dir)
        self.check_directory_path(out_dir)
        self.check_csv_path(refcsv_path)
        
    def check_csv_path(self, path):
        if not os.path.exists(path):
            sys.exit("ERROR: {} does not exist.".format(path))
            
        
    def check_directory_path(self, dir_path):        
        if not os.path.isdir(dir_path):
            sys.exit("ERROR: {} directory does not exist".format(dir_path))
            
            
def test_get_outlier_points(roi_df, wid_df):
    lats = []
    longs = []
    for i in range(roi_df.shape[0]):
        acoord = roi_df['DD'].iloc[i]
        pair = acoord.split()
        x = pair[0][:-1]
        y = pair[1][:-1]
        y = '-' + y
        lats.append(np.float(x))
        longs.append(np.float(y))
    
    coords_vect = np.column_stack((longs, lats))
    # coords_vect = np.column_stack((roi_df['long'], roi_df['lat']))
    # for i in range(coords_vect.shape[0]):
    #     for j in range(coords_vect.shape[1]):
    #         coords_vect[i][j] = coords_vect[i][j].strip('\u200e')
                
    
    
    coords_vect = coords_vect.astype(np.float)
    # print(coords_vect)

    polygon = Polygon(coords_vect)
    
    outlier_list = []
    num = 0
    for i in range(wid_df.shape[0]):
        point = Point(wid_df['long'].iloc[i], wid_df['lat'].iloc[i])
        
        if not polygon.contains(point):
            outlier_list.append(wid_df.iloc[i])
            num += 1
            
    outlier_df = None
    if len(outlier_list) != 0:
        outlier_df = pd.concat(outlier_list, axis=1).transpose()
        outlier_df['orig-csv-length'] = [wid_df.shape[0]]*outlier_df.shape[0]
        print(outlier_df.shape)
        
    else:
        print('No df')
    print('{}: {}'.format(num, wid_df.shape[0]))
    
    return outlier_df
            
def test_batch_get_outliers_points(csv_parent, roi_dir, out_dir, ref):
    print('test')
    roi_wildcard = roi_dir + '*.csv'
    roi_csvs = glob(roi_wildcard)
    
    ref_df = pd.read_csv(ref)
    unkw_df = ref_df.loc[pd.isnull(ref_df['study-site'])]
    
    for rpath in roi_csvs:
        aroi_df = pd.read_csv(rpath)
        base_split = os.path.basename(rpath).split('_')
        packname = ' '.join(base_split[:-2])
        
        pack_df = ref_df.loc[ref_df['study-site'] == packname]
        print(packname)
        print(pack_df)
        
        for i in range(pack_df.shape[0]):
            wid = pack_df['animal-id'].iloc[i]
            # if wid == '32262_33668':
            #     wid = pack_df['tag-id'].iloc[i]
            
            wid_dir = csv_parent + wid
            awolf_csv = test_get_awolf_csvs(wid_dir)
            awolf_df = pd.read_csv(awolf_csv)
            
            olier_df = test_get_outlier_points(aroi_df, awolf_df)
            
            if olier_df is not None:
                out_name = out_dir + '-'.join(base_split[:-2]) + '-' + 'wid-' + wid + '.csv'
                olier_df.to_csv(out_name, index=False)
                
        print('\n\n')
        
        
    
def test_get_awolf_csvs(given_dir):
    csv_wildcard = given_dir + '\\' + '*.csv'
    list_csvs = glob(csv_wildcard)
    
    orig_wolf_csv = None
    for i in range(len(list_csvs)):
        cpath = list_csvs[i]
        split_cpath = cpath.split('-')
        if not split_cpath[-1].startswith('num'):
            orig_wolf_csv = cpath
            
    if orig_wolf_csv is None:
        sys.exit('ERROR: No original individual wolf csv found in {}'.format(given_dir))
    
    return orig_wolf_csv

parent_dir = 'G:\\Brown\\CLPS1191_wintersession\\Module6_final\\GreyWolf\\'
csv_parent_dir = parent_dir + 'IndividualWolfData\\'
pack_area_dir = parent_dir + 'WolfPackTerritories\\'
ref_file = parent_dir + 'Boutin Alberta Grey Wolf-reference-data.csv'
out = parent_dir + 'PackOutliersOutput\\'

filecheck = FILE_CHECKER(csv_parent_dir, pack_area_dir, ref_file, out)

test_batch_get_outliers_points(csv_parent_dir, pack_area_dir, out, ref_file)

