
import numpy as np
import cv2
import os

def load_images(folder):
    files = sorted(os.listdir(folder))
    imgs = [cv2.imread(os.path.join(folder,f),0) for f in files]
    return np.stack(imgs, axis=0)

def reconstruct(volume):
    return volume / 255.0

if __name__ == "__main__":
    vol = load_images("data")
    out = reconstruct(vol)
    print("Volume shape:", out.shape)
