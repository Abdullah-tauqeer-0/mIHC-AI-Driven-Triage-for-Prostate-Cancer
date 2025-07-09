import numpy as np

def tile_slide(slide_path):
    """
    Simulates tiling a WSI.
    Returns a list of dummy patch coordinates or features.
    """
    # In a real app, this would use OpenSlide to read and tile.
    # Here we return a random number of 'patches' (just counts)
    num_patches = np.random.randint(50, 200)
