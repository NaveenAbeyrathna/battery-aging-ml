# battery-aging-ml

The task is to design an ML concept for a battery aging test rig. The customer is building a new (non-lithium)
battery and wants to predict cycle life early, so they need fewer full tests.

Since there is no data from the customer yet, I use the public dataset from
Severson et al. (2019) (124 lithium cells) to test the ideas and to find out
what the test rig needs to measure.

## What I tested

- how good the prediction is from only the first 100 cycles
- how many tested cells are needed before the model is useful
- how much measurement noise the model can handle
- which sensors are really needed

Short version of the results: about 12% error on unseen cells, it gets stable
after around 30 cells, noise up to about 2 mAh is fine, and the full discharge
curve (voltage + capacity) is the most important measurement.

## Folders

- `data/raw` - the original .mat files (not in git, too big)
- `data/processed` - converted data and features.csv (not in git)
- `src/battery_ml` - functions I use in more than one notebook
- `notebooks` - one notebook per step, run them in order (01 to 06)
- `scripts` - one-time scripts for preparing the data
- `figures`, `results` - plots and tables for the report

## How to run it

I used Python 3.11 with uv:

```
uv sync
source .venv/bin/activate
```

Getting the data:

1. Download the three `*_batchdata_updated_struct_errorcorrect.mat` files from
   https://data.matr.io/1/projects/5c48dd2bc625d700019f3204 and put them in `data/raw`.
2. Convert them with the BuildPkl_Batch1-3 notebooks from the authors' repo
   (https://github.com/rdbraatz/data-driven-prediction-of-battery-cycle-life-before-capacity-degradation).
   With a new h5py version you have to change `.value` to `[()]`.
3. Run `python scripts/combine_batches.py` to get `data/processed/severson_all.pkl`.

After that just open the notebooks and run them one after the other.

## Notebooks

1. `explore_data` - first look at the data
2. `features` - features from the first 100 cycles
3. `models` - ElasticNet and Gaussian process
4. `battery_test` - error vs number of training cells
5. `noise_adding` - adding noise to the measurements
6. `sensors_test` - removing sensors one by one

