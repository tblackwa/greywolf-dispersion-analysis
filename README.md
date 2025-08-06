# greywolf-dispersion-analysis

This project involves analyzing a GIS/GPS dataset of Grey Wolves in Alberta, Canada, to locate potential wolf dispersers for my final project of CLPS 1191 - Observing Animals: Methods for Animal Behavior Research.

## Motivation:

There's not much research performed on Grey Wolf dispersers (i.e., wolves that leave their pack and pack's habitat for potentially better prospects) due to the issue of keeping track of potential wolf dispersers. 
A disperser may travel over 100 km to find another pack to join. A disperser may travel to the next nearby wolf pack a few km away. It's difficult to objectively and positively determine if a wolf is a disperser or
if they decided to travel out of their territory for different reasons. Therefore, this analysis aims to filter out wolves that are potential dispersers and with the lack of research performed on dispersers,
this analysis may yield more observable trends in dispersers due to the high-throughput data of multiple wolves in the dataset.

## Installation:

The coding files utilize `numpy`, `matplotlib`, and `pandas` to perform the data preprocessing, data analysis, and graph creation of the project. It also uses `shapely` to create a ROI (regions of interest)
from a list of coordinates to outline each wolf pack's territory in the Alberta, Canada region. It's used to determine if passed GPS data exists within the ROIs or not. These ROIs are determined 
by viewing the entire GPS data set in ArcGIS to find the clusters of data on the Alberta map (clusters = a wolf pack's territory). The ROIs coordinates are created within ArcGIS and exported to be used by
`shapely`.

Enter this command within your terminal to install the required libraries:

```bash
pip install numpy pandas matplotlib shapely
```

## Outline of the Analysis Pipeline:

