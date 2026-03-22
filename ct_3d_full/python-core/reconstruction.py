
import numpy as np
from skimage import measure
import trimesh

def generate_dummy_volume():
    x,y,z = np.indices((50,50,50))
    sphere = (x-25)**2+(y-25)**2+(z-25)**2 < 20**2
    return sphere.astype(float)

def reconstruct():
    vol = generate_dummy_volume()
    verts, faces, _, _ = measure.marching_cubes(vol, 0.5)
    mesh = trimesh.Trimesh(vertices=verts, faces=faces)
    mesh.export("output.stl")
    return "done"

if __name__=="__main__":
    print(reconstruct())
