
import numpy as np
from skimage import measure
import trimesh

def generate():
    x,y,z=np.indices((64,64,64))
    return ((x-32)**2+(y-32)**2+(z-32)**2<20**2).astype(float)

def run():
    v=generate()
    verts,faces,_,_=measure.marching_cubes(v,0.5)
    trimesh.Trimesh(verts,faces).export("output.stl")
    return "done"

if __name__=="__main__":
    print(run())
