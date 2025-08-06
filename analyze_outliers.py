# -*- coding: utf-8 -*-
"""
Created on Sat Jan 14 20:47:40 2023

@author: Tyler

Performs analyses on the wolf data outside of the pack territories.
"""

import os
import sys
import numpy as np
import pandas as pd
from glob import glob
from datetime import datetime
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches

class FILE_CHECKER:
    def __init__(self, csv_dir, refcsv_path, out_dir):
        self.check_directory_path(csv_dir)
        self.check_directory_path(out_dir)
        self.check_csv_path(refcsv_path)
        
    def check_csv_path(self, path):
        if not os.path.exists(path):
            sys.exit("ERROR: {} does not exist.".format(path))
            
        
    def check_directory_path(self, dir_path):        
        if not os.path.isdir(dir_path):
            sys.exit("ERROR: {} directory does not exist".format(dir_path))
            
            
def test_get_outlier_wids_and_dfs(csv_dir, ref):
    csv_wildcard = csv_dir + '*.csv'
    csv_paths = glob(csv_wildcard)
    pack_dict = {}
    wid_dict = {}
    wid_df_dict = {}
    for path in csv_paths:
        spath = path.removesuffix('.csv')
        split_path = os.path.basename(spath).split('-')
        packname = ' '.join(split_path[0:-2])
        wid = split_path[-1]
        
        wid_df_dict[wid] = pd.read_csv(path)
        wid_dict[wid] = packname
        try:
            pack_dict[packname].append(wid)
        except:
            pack_dict[packname] = [wid]
            
    return pack_dict, wid_dict, wid_df_dict

def test_get_percent_wid_outliers(dfd, wd, pad):
    num_index = list(dfd.keys())
    colnames = ['num-outliers', 'num-orig-points', 'percent-outliers', 'wolf-pack']
    percent_df = pd.DataFrame(index=num_index, columns=colnames)
    
    for wid in dfd:
        df = dfd[wid]
        nout = df.shape[0]
        total_num = df['orig-csv-length'].iloc[0]
        percent = nout/total_num
        percent_df.loc[wid] = [nout, total_num, percent, wd[wid]]
        
    print(percent_df)

    return percent_df

def test_check_inside_points():
    parent_dir = 'G:\\Brown\\CLPS1191_wintersession\\Module6_final\\GreyWolf\\'
    csv_parent_dir = parent_dir + 'PackOutliersOutput\\'
    outlier_csv = csv_parent_dir + 'Grand-Rapids-Pack-wid-33674.csv'
    orig_csv = parent_dir + 'IndividualWolfData\\33674\\wid-33674.csv'
    
    # outlier_csv = csv_parent_dir + 'North-Pack-wid-33679.csv'
    # orig_csv = parent_dir + 'IndividualWolfData\\33679\\wid-33679.csv'
    
    out_df = pd.read_csv(outlier_csv)
    orig_df = pd.read_csv(orig_csv)
    
    df_all = orig_df.merge(out_df.drop_duplicates(), on=['long','lat','timestamp'], 
                            how='left', indicator=True)
    
    in_pts = df_all.loc[df_all['_merge'] == 'left_only']
    print(in_pts)
    print(in_pts['timestamp'].iloc[0])
    print(in_pts['timestamp'].iloc[-1])
    print()
    print(out_df['timestamp'].iloc[0])
    print(out_df['timestamp'].iloc[-1])
    print()
    print(orig_df['timestamp'].iloc[0])
    print(orig_df['timestamp'].iloc[-1])
    
def test_calc_time_diff(dfd):
    for wid in dfd:
        wid_df = dfd[wid]
        time_diff = []
        time_diff_mins = []
        time_diff_hours = []
        
        for i in range(wid_df.shape[0] - 1):
            timestamp = wid_df['timestamp'].iloc[i]
            ntimestamp = wid_df['timestamp'].iloc[i+1]
            dtime = datetime.strptime(timestamp, "%Y-%m-%d %H:%M:%S.%f")
            ndtime = datetime.strptime(ntimestamp, "%Y-%m-%d %H:%M:%S.%f")
            
            diff = ndtime - dtime
            time_diff.append(diff.total_seconds())
            time_diff_mins.append(diff.total_seconds()/60)
            time_diff_hours.append(diff.total_seconds()/(60*60))
            
            
        time_diff.append(None)
        time_diff_mins.append(None)
        time_diff_hours.append(None)
        dfd[wid]['time-diff-secs'] = time_diff
        dfd[wid]['time-diff-mins'] = time_diff_mins
        dfd[wid]['time-diff-hours'] = time_diff_hours
        print()
    

def test_get_time_diff_around_death(dfd, pdf, pad, ref):
    ref_df = pd.read_csv(ref)
    wdeaths = ref_df.loc[ref_df['animal-death-comments'].notna()]
    pdf['death-iloc'] = [None]*pdf.shape[0]
    pdf['death-diff'] = [None]*pdf.shape[0]
    
    for i in range(wdeaths.shape[0]):
        wrow = wdeaths.iloc[i]
        wid = wrow['animal-id']
        if wid == '32257':
            wid_tag_off = "2012-07-21 10:01:00.0000"
        else:
            wid_tag_off = wrow['deploy-off-date']
            
        
        wid_pack = wrow['study-site']
        print('{} death date {}'.format(wid_pack, wid_tag_off))
        tag_time = datetime.strptime(wid_tag_off,"%Y-%m-%d %H:%M:%S.%f")
        
        for other_wid in pad[wid_pack]:
            if other_wid != wid and pdf.loc[other_wid]['percent-outliers'] > 0.015:
                adf = dfd[other_wid]
                
                for j in range(adf.shape[0]):
                    time = adf['timestamp'].iloc[j]
                    dtime = datetime.strptime(time, "%Y-%m-%d %H:%M:%S.%f")
                    diff = dtime - tag_time
                    
                    if diff.total_seconds() > 0:
                        pdf.loc[other_wid]['death-iloc'] = j + 1
                        print(adf['timestamp'].iloc[j])
                        break
                    
            else:
                pdf.loc[other_wid]['death-iloc'] = -1
                        
                    
            
            adf = dfd[other_wid]
            
            start = adf['timestamp'].iloc[0]
            
            start_time = datetime.strptime(start, "%Y-%m-%d %H:%M:%S.%f")
            tag_time = datetime.strptime(wid_tag_off,"%Y-%m-%d %H:%M:%S.%f")
            
            diff = start_time - tag_time
            pdf.loc[other_wid]['death-diff'] = diff.days
            
            # if pdf.loc[other_wid]['percent-outliers'] > 0.01:
            #     df_list.append(pdf.loc[other_wid]):
            # print(diff.total_seconds()/(60*60*24))
            print(start)
            print('{}, wid {}, {} days'.format(wid_pack, other_wid, diff.total_seconds()/(60*60*24)))
            print('percent outliers: {}'.format(pdf.loc[other_wid]['percent-outliers']))
            print()
            # if diff.total_seconds() > 0:
                
        
    return pdf
    

def test_get_ind_data(pdf, ref):
    ref_df = pd.read_csv(ref)
    pdf['sex'] = [None]*pdf.shape[0]
    pdf['age'] = [None]*pdf.shape[0]    
    pdf_one = pdf.loc[pdf['percent-outliers'] > 0.015]
    
    for i in range(pdf_one.shape[0]):
        row = pdf_one.iloc[i]
        wid = row.name
        refrow = ref_df.loc[ref_df['animal-id'] == wid]
        wid_age = refrow['animal-life-stage'].iloc[0]
        wid_sex = refrow['animal-sex'].iloc[0]
        print('{}: {}, {}'.format(wid, wid_age, wid_sex))
        
        pdf.loc[wid]['age'] = wid_age
        pdf.loc[wid]['sex'] = wid_sex
    
    return pdf

def test_combine_potential_csvs(dfd, pdf, input_dir):
    output_dir = 'G:\\Brown\\CLPS1191_wintersession\\Module6_final\\GreyWolf\\CombinedOutliers\\'
    csv_name = 'potential_dispersers_data.csv'
    output_path = output_dir + csv_name
    
    pdf_one = pdf.loc[pdf['percent-outliers'] > 0.015]
    list_dfs = []
    
    sa_num = 1
    
    for i in range(pdf_one.shape[0]):
        arow = pdf_one.iloc[i]
        wid = arow.name
        adf = dfd[wid]
        pack = arow['wolf-pack']
        
        if arow['wolf-pack'] == 'South Athabasca Pack':
            pack_wolf_name = pack[:-5] + ' Wolf ' + str(sa_num)
            names = [pack_wolf_name]*adf.shape[0]
            adf['packname'] = names
            sa_num += 1
        else:
            pack_wolf_name = pack[:-5] + ' wolf'
            names = [pack_wolf_name]*adf.shape[0]
            adf['packname'] = names
            
        list_dfs.append(adf)
        
    # outlier_df = pd.concat(list_dfs, axis=1).transpose()
    outlier_df = pd.concat(list_dfs, axis=0)
    
    # outlier_df = pd.concat(outlier_list, axis=1).transpose()
    # olier_df.to_csv(out_name, index=False)
    outlier_df.to_csv(output_path, index=False)
    

def test_graph_percent_bins(pdf):
    cols = ['> 1.5%', '1.5% - 10%', '< 10%']
    y = [0]*3
    
    for i in range(pdf.shape[0]):
        percent = pdf['percent-outliers'].iloc[i]
        if percent < 0.015:
            y[0] += 1
        elif percent > 0.1:
            y[1] += 1
        else:
            y[2] += 1
    
    plt.figure(figsize=(10,10))
    plt.bar(cols, y, width=0.4, color='blue', alpha=0.6)
    
    plt.xticks(fontsize=18)
    plt.yticks(fontsize=18)
    plt.xlabel("Percent of outliers", fontdict={'fontsize': 20}, labelpad=10)
    plt.ylabel("Number of wolves", fontdict={'fontsize': 20}, labelpad=10)
    # plt.title("Percentages of Outliers, n = {}".format(np.sum(y)),
              # fontdict={'fontsize': 24})
    # plt.title("n = {}".format(np.sum(y)),
              # fontdict={'fontsize': 24})
    
    
    blue_patch = mpatches.Patch(color='blue', label="n = {}".format(np.sum(y)), alpha=0.6)
    # red_patch = mpatches.Patch(color='red', label='Non-human-caused death', alpha=0.6)
    plt.legend(handles=[blue_patch], fontsize=16)
    plt.show()

# def test_graph_age(pdf):
#     age_cols = ['Yearling', 'Sub-adult', 'Adult']
#     fpdf = pdf.loc[pdf['percent-outliers'] > 0.015]
#     adult = fpdf.loc[fpdf['age'] == 'AD'].shape[0]
#     sub_adult = 0
#     yearling = 0
#     age = [yearling, sub_adult, adult]
    
#     plt.figure(figsize=(10,10))
#     plt.bar(age_cols, age, width=0.4)
    
#     plt.xlabel("Age Type")
#     plt.ylabel("Number of Wolves")
#     plt.title("Age of Wolves above 15% Outlier Threshold")
#     plt.show()

# def test_graph_sex(pdf):
#     sex_cols = ['Male', 'Female', 'NA']
    
#     fpdf = pdf.loc[pdf['percent-outliers'] > 0.015]
#     males = fpdf.loc[fpdf['sex'] == 'm'].shape[0]
#     females = 0
#     unknown = 1
#     sex = [males, females, unknown]
    
#     plt.figure(figsize=(10,10))
#     plt.bar(sex_cols, sex, width=0.4)
    
#     plt.xlabel("Sex")
#     plt.ylabel("Number of Wolves")
#     plt.title("Sex of Wolves above 15% Outlier Threshold")
#     plt.show()
    
def test_table_sex_age(pdf):
    sex_cols = ['Male', 'Female', 'NA']
    age_cols = ['Yearling', 'Sub-adult', 'Adult']
    fpdf = pdf.loc[pdf['percent-outliers'] > 0.015]
    adult = fpdf.loc[fpdf['age'] == 'AD'].shape[0]
    sub_adult = 0
    yearling = 0
    age = [yearling, sub_adult, adult]
    
    males = fpdf.loc[fpdf['sex'] == 'm'].shape[0]
    females = 0
    unknown = 1
    sex = [males, females, unknown]
    
    table_data = [['AGE', 'Disperser Count', 'Dataset Count'],
                   ['Yearling', yearling, 1],
                   ['Sub-Adult', sub_adult, 1],
                   ['Adult', adult, 29],
                   ['', '', ''],
                   ['SEX', 'Disperser Count', 'Dataset Count'],
                   ['Male', males, 15],
                   ['Female', females, 13],
                   ['NA', unknown, 3]]
    
    # table_data = [['AGE', 'COUNT'],
    #               ['Yearling', yearling],
    #               ['Sub-Adult', sub_adult],
    #               ['Adult', adult],
    #               ['', ''],
    #               ['SEX', 'COUNT'],
    #               ['Male', males],
    #               ['Female', females],
                  # ['NA', unknown]]
    fig, ax = plt.subplots()
    
    table = ax.table(table_data, loc='center')
    table.set_fontsize(16)
    table.scale(1.5,3)
    ax.axis('off')
    
    plt.show()
    
    
def test_graph_outlier_death_diff(pdf):
    pack_cols = ['Ells Wolf', 'Grand Rapids Wolf', 'North Wolf']
    fpdf = pdf.loc[pdf['death-iloc'] > -1]
    nearest_death_outlier = []
    noutliers = list(fpdf['num-outliers'])
    for i in range(fpdf.shape[0]):
        row = fpdf.iloc[i]
        # percentage = (row['death-iloc'] / row['num-outliers']) * 100
        # nearest_death_outlier.append(round(percentage, 1))
        nearest_death_outlier.append(row['death-iloc'])
        # lstr = 'n = {}'.format(row['num-outliers'])
        # noutliers.append(lstr)
        
    table_data = [nearest_death_outlier, noutliers]
        
    plt.figure(figsize=(10,10))
    handles = plt.bar(pack_cols,
                      fpdf['death-diff'],
                      width=0.4,
                      color=['blue', 'red', 'red'],
                      alpha=0.6)
    # plt.legend(labels=noutliers)
    # plt.xlabel("Pack wolf is asssociated with")
    plt.xticks(fontsize=18)
    plt.yticks(fontsize=18)
    # plt.xlabel("Percent of outliers", fontdict={'fontsize': 20}, labelpad=10)
    plt.ylabel("Time Difference (Days)", fontdict={'fontsize': 20})
    plt.title("Time Difference between Start Outlier and Wolf Death", fontdict={'fontsize': 24})
    # table = plt.table(table_data,
    #                   rowLabels=['Death occurred near outlier:', 'Number of outliers'],
    #                   colLabels=pack_cols,
    #                   loc='bottom')
    # table.set_fontsize(18)
    # table.scale(1,4)
    
    blue_patch = mpatches.Patch(color='blue', label='Human-caused death', alpha=0.6)
    red_patch = mpatches.Patch(color='red', label='Non-human-caused death', alpha=0.6)
    plt.legend(handles=[blue_patch, red_patch], fontsize=16)
    
    plt.show()
            
        
    

def test_graph_outlier_time_death(pdf):
    pack_cols = ['Ells Wolf', 'Grand Rapids Wolf', 'North Wolf']
    
    fpdf = pdf.loc[pdf['death-iloc'] > -1]
    # nearest_death_outlier = [fpdf['death-iloc'].iloc[0] / fpdf['num-outliers'].iloc[0],
    #                          fpdf['death-iloc'].iloc[1] / fpdf['num-outliers'].iloc[1],
    #                          fpdf['death-iloc'].iloc[2] / fpdf['num-outliers'].iloc[2]]
    
    nearest_death_outlier = []
    noutliers = []
    for i in range(fpdf.shape[0]):
        row = fpdf.iloc[i]
        nearest_death_outlier.append(row['death-iloc'] / row['num-outliers'])
        
        lstr = 'n = {}'.format(row['num-outliers'])
        noutliers.append(lstr)
        
    print(fpdf['wolf-pack'])    
    
    plt.figure(figsize=(10,10))
    plt.bar(pack_cols, nearest_death_outlier, width=0.4)
    plt.legend(labels=noutliers)
    plt.xlabel("Pack wolf is asssociated with")
    plt.ylabel("Percent of Outliers have occurred")
    plt.title("Percentage of Outliers Occurred by Wolf Death Date")
    plt.show()
        
# def test_graph_death_diff(pdf):
    

parent_dir = 'G:\\Brown\\CLPS1191_wintersession\\Module6_final\\GreyWolf\\'
csv_parent_dir = parent_dir + 'PackOutliersOutput\\'
ref_file = parent_dir + 'Boutin Alberta Grey Wolf-reference-data.csv'
out = parent_dir + 'TestAnalysisOutput\\'

packd, widd, wdfd = test_get_outlier_wids_and_dfs(csv_parent_dir,
                                                  ref_file)

percent_df = test_get_percent_wid_outliers(wdfd, widd, packd)
# test_check_inside_points()
# test_calc_time_diff(wdfd)
percent_df = test_get_time_diff_around_death(wdfd, percent_df, packd, ref_file)
percent_df = test_get_ind_data(percent_df, ref_file)


test_graph_percent_bins(percent_df)
# test_graph_age(percent_df)
# test_graph_sex(percent_df)
# test_graph_outlier_time_death(percent_df)
# test_graph_outlier_death_diff(percent_df)
# test_table_sex_age(percent_df)


# test_combine_potential_csvs(wdfd, percent_df, csv_parent_dir)