import pandas as pd
import numpy as np
import os
from .tiling_and_features import tile_slide, run_model_on_slide

CACHE_FILE = "test_predictions_cache.csv"

def compute_and_cache_test_outputs(test_df):
    """
    Runs inference on all slides in test_df and saves to disk.
