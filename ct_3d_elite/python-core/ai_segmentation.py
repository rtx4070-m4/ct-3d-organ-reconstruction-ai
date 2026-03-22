
import torch
import torch.nn as nn

class SimpleUNet(nn.Module):
    def __init__(self):
        super().__init__()
        self.enc = nn.Sequential(nn.Conv2d(1,16,3,padding=1), nn.ReLU())
        self.dec = nn.Sequential(nn.Conv2d(16,1,3,padding=1), nn.Sigmoid())

    def forward(self,x):
        x = self.enc(x)
        x = self.dec(x)
        return x

def load_model():
    model = SimpleUNet()
    return model
