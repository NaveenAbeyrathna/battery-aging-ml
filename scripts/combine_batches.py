import pickle
import numpy as np

"""
This script combines the three Severson batches into one dictionary and saves it as a pickle file.
"""
raw = "data/processed/"

batch1 = pickle.load(open(raw + "batch1.pkl", "rb"))
batch2 = pickle.load(open(raw + "batch2.pkl", "rb"))
batch3 = pickle.load(open(raw + "batch3.pkl", "rb"))


for key in ["b1c8", "b1c10", "b1c12", "b1c13", "b1c22"]:
    del batch1[key]

b1_keys = ["b1c0", "b1c1", "b1c2", "b1c3", "b1c4"]
b2_keys = ["b2c7", "b2c8", "b2c9", "b2c15", "b2c16"]
add_len = [662, 981, 1060, 208, 482]

for i in range(5):
    k1 = b1_keys[i]
    k2 = b2_keys[i]
    batch1[k1]["cycle_life"] = batch1[k1]["cycle_life"] + add_len[i]

    for name in batch1[k1]["summary"].keys():
        old = batch1[k1]["summary"][name]
        new = batch2[k2]["summary"][name]
        if name == "cycle":
            new = new + len(old)
        batch1[k1]["summary"][name] = np.hstack((old, new))

    last = len(batch1[k1]["cycles"].keys())
    j = 0
    for ck in batch2[k2]["cycles"].keys():
        batch1[k1]["cycles"][str(last + j)] = batch2[k2]["cycles"][ck]
        j = j + 1

for key in b2_keys:
    del batch2[key]

for key in ["b3c37", "b3c2", "b3c23", "b3c32", "b3c42", "b3c43"]:
    del batch3[key]

all_cells = {}
for b in [batch1, batch2, batch3]:
    for key in b.keys():
        all_cells[key] = b[key]

print("Number of cells:", len(all_cells))

pickle.dump(all_cells, open(raw + "severson_all.pkl", "wb"))