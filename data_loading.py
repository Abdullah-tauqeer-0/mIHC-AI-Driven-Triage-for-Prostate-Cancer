import pandas as pd
import numpy as np

def load_panda_metadata():
    """
    Simulates loading the PANDA dataset metadata.
    Returns a DataFrame with columns: slide_id, site, patient_id, isup_grade.
    """
    # Simulate 2100 test slides as per spec
    # benign (0): 400, isup1: 350, isup2: 400, isup3: 350, isup4: 300, isup5: 300
    
    counts = {
        0: 400,
        1: 350,
        2: 400,
        3: 350,
        4: 300,
        5: 300
    }
    
