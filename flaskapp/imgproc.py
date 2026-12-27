import numpy as np
from PIL import Image, ImageEnhance
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import os

def change_brightness(img, factor):
    enhancer = ImageEnhance.Brightness(img)
    return enhancer.enhance(factor)

def save_histograms(img_before, img_after, out_dir='static'):
    paths = {}
    for name, img in (('before', img_before), ('after', img_after)):
        arr = np.array(img.convert('RGB'))
        fig, ax = plt.subplots(figsize=(6, 3))
        for i, c in enumerate(('r', 'g', 'b')):
            ax.hist(arr[..., i].ravel(), bins=256, color=c, alpha=0.5)
        ax.set_title(f'Color distribution ({name})')
        ax.set_xlabel('Intensity')
        ax.set_ylabel('Count')
        p = os.path.join(out_dir, f'hist_{name}.png')
        fig.savefig(p, bbox_inches='tight')
        plt.close(fig)
        paths[name] = p
    return paths
