# AeroTwin - Week 1: Mathematical Modeling
# PINN for 2D/3D Heat Equation: dT/dt = alpha * (d2T/dx2 + d2T/dy2 + d2T/dz2)
# Network predicts Temperature T from (x, y, z, t)

import torch
import torch.nn as nn

class PINN(nn.Module):
    def __init__(self, layers=[4, 50, 50, 50, 1]):
        super().__init__()
        net = []
        for i in range(len(layers) - 1):
            net.append(nn.Linear(layers[i], layers[i+1]))
            if i < len(layers) - 2:
                net.append(nn.Tanh())
        self.net = nn.Sequential(*net)

    def forward(self, x, y, z, t):
        inputs = torch.cat([x, y, z, t], dim=1)
        return self.net(inputs)

def pde_residual(model, x, y, z, t, alpha=0.1):
    x.requires_grad_(True)
    y.requires_grad_(True)
    z.requires_grad_(True)
    t.requires_grad_(True)

    T = model(x, y, z, t)

    dT_dt = torch.autograd.grad(T, t, grad_outputs=torch.ones_like(T), create_graph=True)[0]
    dT_dx = torch.autograd.grad(T, x, grad_outputs=torch.ones_like(T), create_graph=True)[0]
    dT_dy = torch.autograd.grad(T, y, grad_outputs=torch.ones_like(T), create_graph=True)[0]
    dT_dz = torch.autograd.grad(T, z, grad_outputs=torch.ones_like(T), create_graph=True)[0]

    d2T_dx2 = torch.autograd.grad(dT_dx, x, grad_outputs=torch.ones_like(dT_dx), create_graph=True)[0]
    d2T_dy2 = torch.autograd.grad(dT_dy, y, grad_outputs=torch.ones_like(dT_dy), create_graph=True)[0]
    d2T_dz2 = torch.autograd.grad(dT_dz, z, grad_outputs=torch.ones_like(dT_dz), create_graph=True)[0]

    residual = dT_dt - alpha * (d2T_dx2 + d2T_dy2 + d2T_dz2)
    return residual

if __name__ == "__main__":
    model = PINN()
    x = torch.rand(10, 1, requires_grad=True)
    y = torch.rand(10, 1, requires_grad=True)
    z = torch.rand(10, 1, requires_grad=True)
    t = torch.rand(10, 1, requires_grad=True)
    res = pde_residual(model, x, y, z, t)
    print("PDE Residual shape:", res.shape)
    print("AeroTwin PINN ready - Week 1")
