# Turbine Blade Physics

## Problem
Hot gas heats the turbine blade. Uneven temperature creates thermal stress, which can crack the blade.

## Heat Equation
dT/dt = alpha * (d2T/dx2 + d2T/dy2)

- T = temperature
- t = time
- x, y = position on the blade
- alpha = thermal diffusivity of the blade material

## Goal for PINN
The neural network learns T(x, y, t) while obeying the heat equation above, not just fitting data.
