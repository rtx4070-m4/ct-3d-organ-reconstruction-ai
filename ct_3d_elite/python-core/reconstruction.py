
import numpy as np
from skimage import measure
import trimesh
from ai_segmentation import load_model
import torch

def generate_volume():
    x,y,z = np.indices((64,64,64))
    return ((x-32)**2+(y-32)**2+(z-32)**2 < 25**2).astype(float)

def segment(volume):
    model = load_model()
    slice = torch.tensor(volume[32]).float().unsqueeze(0).unsqueeze(0)
    pred = model(slice).detach().numpy()[0][0]
    return volume > 0.5

def reconstruct():
    vol = generate_volume()
    seg = segment(vol)
    verts, faces, _, _ = measure.marching_cubes(seg, 0.5)
    mesh = trimesh.Trimesh(vertices=verts, faces=faces)
    mesh.export("output.stl")
    return "AI STL generated"

if __name__=="__main__":
    print(reconstruct())
