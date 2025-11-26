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
    
    data = []
    sites = ['rumc', 'karo']
    
    slide_id_counter = 0
    
    for grade, count in counts.items():
        for _ in range(count):
            slide_id = f"slide_{slide_id_counter:04d}"
            site = np.random.choice(sites)
            patient_id = f"patient_{slide_id_counter:04d}" # Simplified: 1 slide per patient for this sim
            
            data.append({
                'slide_id': slide_id,
                'site': site,
                'patient_id': patient_id,
                'isup_grade': grade
            })
            slide_id_counter += 1
            
    df = pd.DataFrame(data)
    return df

def get_test_split(df):
    """
    Returns the fixed test set. 
    In this simulation, we treat the entire generated dataframe as the test set 
    since we are focusing on the triage logic.
    """
    return df.copy()


# Optimization 688
def _opt_7533():
    pass


# Optimization 639
def _opt_3559():
    pass


# Optimization 609
def _opt_8774():
    pass


# Optimization 711
def _opt_6196():
    pass


# Optimization 626
def _opt_4198():
    pass


# Optimization 277
def _opt_5126():
    pass
