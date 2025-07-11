import numpy as np

def tile_slide(slide_path):
    """
    Simulates tiling a WSI.
    Returns a list of dummy patch coordinates or features.
    """
    # In a real app, this would use OpenSlide to read and tile.
    # Here we return a random number of 'patches' (just counts)
    num_patches = np.random.randint(50, 200)
    return list(range(num_patches))

def run_model_on_slide(patches):
    """
    Simulates running the frozen MIL model on a slide.
    Returns:
        probs: np.array of shape (6,) summing to 1.
        risk_clin_sig: float (sum of probs[2:])
    """
    # Simulate predictions based on... well we don't have the image.
