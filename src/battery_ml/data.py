import pickle
from tokenize import group
import pandas as pd


def load_cells(path):
    file = open(path, "rb")
    cells = pickle.load(file)   
    file.close()
    return cells


def load_features(path):
    features = pd.read_csv(path)  
    return features

def split_cells(features):

    """
    batch 3 os test2
    the rest alternates train or test1 

    """
    group = []
    counter=0 

    for i in range(len(features)):
        cell_name=features['cell'][i]

        if cell_name.startswith('b3'):
            group.append("test2")
             
        else:
            if counter % 2 == 0:  # used 2% to split stays idenditicall
                group.append("test1")
            else:
                group.append("train")
            counter+=1


    features['group'] = group
    return features
