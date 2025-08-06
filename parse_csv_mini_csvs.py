# -*- coding: utf-8 -*-
"""
Created on Thu Jan  5 18:52:10 2023

@author: Tyler F. Blackwater

Divides up a csv of movement data of wolves into separate csvs 
with only one wolf's movement data. Furthermore, if the individual
wolf data exceeds 4000 data rows (including header) then the rest is 
copied into another csv. Csv filename is wolf_(animal_id)_datax.csv
where x is the current number while copying 3999 rows of data to the
csv. 
"""

import os
import sys
import shutil
import pandas as pd

class FILE_CHECKER:
    def __init__(self, csv_path, refcsv_path, output_path):
        self._csv_path = csv_path
        self._output_path = output_path
        
        self.check_output_directory_path()
        self.check_csv_path(csv_path)
        self.check_csv_path(refcsv_path)
        
        
    def check_csv_path(self, path):
        if not os.path.exists(path):
            sys.exit("ERROR: {} does not exist.".format(path))
        
    def check_output_directory_path(self):        
        if not os.path.isdir(self._output_path):
            sys.exit("ERROR: {} directory does not exist".format(self._output_path))
        
        
class PDDF_PARSER:
    def __init__(self, csv_path, ref_path):
        # Convert csv into a pandas dataframe. Must have low_memory=False
        # to allow pandas to allow individual-local-identifier column
        # to turn integers and strings (some ids have xxx_xxx making them strings)
        # into all strings.
        # Fine to do this because the dataframe only takes 28.7 MBs of RAM memory.
        self._df = pd.read_csv(csv_path, low_memory=False)
        self._refdf = pd.read_csv(ref_path)
        self._special_wid = '32262_33668'
        self._snum = 0
        
        
    def get_awolf_data(self, wid):
        wid_df = self._df.loc[self._df['individual-local-identifier'] == wid]
        
        # if wid != self._special_wid:
        #     wid_df = self._df.loc[self._df['individual-local-identifier'] == wid]
        # else:
        #     swid = self._special_wid.split('_')
        #     if self._snum == 0:
        #         wid_df = self._df.loc[self._df['tag-local-identifier'] == int(swid[0])]
        #     else:
        #         wid_df = self._df.loc[self._df['tag-local-identifier'] == int(swid[1])]
        return wid_df
    
    def split_awolf_data(self, wid_df):
        df_list = []
        max_rows = 3999
        i = 0
        j = max_rows
        while j < wid_df.shape[0]:
            cur_df = wid_df.iloc[i:j]
            df_list.append(cur_df)
            i = j
            j += max_rows
            
        cur_df = wid_df.iloc[i:]
        df_list.append(cur_df)
        
        return df_list
    
    def copy_data_to_csv(self, output_path):
        wstr = '\\wid-'
        unique_ids = set(self._refdf['animal-id'])
        for wid in unique_ids:
            # create/overwrite wolf id directory
            wid_path = self.create_wolf_folder(wid, output_path)
            
            # get data associated with wolf id as a dataframe
            adf = self.get_awolf_data(wid)
            full_wolf_filename = wid_path + wstr + wid + ".csv"
            adf.to_csv(full_wolf_filename, index=False)
            
            if adf.shape[0] > 3999:
                # write each df to a separate csv to output directory.
                dfs = self.split_awolf_data(adf)
                csv_num = 1
                for df in dfs:
                    wolf_filename = wid_path + wstr + wid + "-num" + str(csv_num) + ".csv"
                    df.to_csv(wolf_filename, index=False)
                    csv_num += 1
                    
        
    def create_wolf_folder(self, wid, output_path):
        wid_path = output_path + '\\' + wid
        if os.path.isdir(wid_path):
            print("STATUS: overwriting {} directory and files within".format(wid))
            shutil.rmtree(wid_path)
        
        os.makedirs(wid_path)
        print("STATUS: {} directory successfully created\n".format(wid))
        
        return wid_path



csv_dir = 'G:\\Brown\\CLPS1191_wintersession\\Module6_final\\GreyWolf\\'
csv_file = csv_dir + 'Boutin Alberta Grey Wolf.csv'
ref_file = csv_dir + 'Boutin Alberta Grey Wolf-reference-data.csv'
outpath = csv_dir + 'IndividualWolfData\\'

filecheck = FILE_CHECKER(csv_file, ref_file, outpath)
csv_parser = PDDF_PARSER(csv_file, ref_file)
csv_parser.copy_data_to_csv(outpath)

print("STATUS: Successfully split data into wolf id csvs.")