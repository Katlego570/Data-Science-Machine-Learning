import torch
import torch.nn as nn

class PINN(nn.Module):
    def __init__(self):
        super().__init__()
        # Input: x, y, t  ->  Output: temperature T
        self.net = nn.Sequential(
            nn.Linear(3, 50),
            nn.Tanh(),
            nn.Linear(50, 50),
            nn.Tanh(),
            nn.Linear(50, 50),
            nn.Tanh(),
            nn.Linear(50, 1)
        )

    def forward(self, x, y, t):
        inputs = torch.cat([x, y, t], dim=1)
        return self.net(inputs)

if __name__ == "__main__":
    model = PINN()
    print(model)
    print("AeroTwin PINN skeleton ready")

def physics_loss(model, x, y, t, alpha=0.01):
    x.requires_grad_(True)
    y.requires_grad_(True)
    t.requires_grad_(True)

    T = model(x, y, t)

    T_t = torch.autograd.grad(T, t, torch.ones_like(T), create_graph=True)[0]
    T_x = torch.autograd.grad(T, x, torch.ones_like(T), create_graph=True)[0]
    T_y = torch.autograd.grad(T, y, torch.ones_like(T), create_graph=True)[0]

    T_xx = torch.autograd.grad(T_x, x, torch.ones_like(T_x), create_graph=True)[0]
    T_yy = torch.autograd.grad(T_y, y, torch.ones_like(T_y), create_graph=True)[0]

    # Heat equation: T_t = alpha * (T_xx + T_yy)
    residual = T_t - alpha * (T_xx + T_yy)
    return torch.mean(residual ** 2)
