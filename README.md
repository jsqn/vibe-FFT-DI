# Introduction
This is a test to check how useful can vibecoding tools be in physics/engineering. My goal was to implement a complex algorithm in python with gemini LLM, with only the original paper as reference. 

The only conceptual mistake in the code has been the following line:
```python
FFT_H = np.fft.fft2(np.fft.ifft2shift(H))
```
where the correct line is:
```python
FFT_H = np.fft.fft2(H)
```
After noticing the issue, the LLM still justified itself that the ifft should be there. 
More minor mistakes were detected like the init file being empty.

- LLM used to convert paper to prompt: Gemini 2.5 Pro
- Tool for generating the code: gemini-cli
- Paper used: https://doi.org/10.1364/AO.45.001102
- The idea of using FFT-DI came from this optics library: https://github.com/optbrea/diffractio
- Generated code: https://github.com/jsqn/vibe-FFT-DI

# Vibecoded: Rayleigh-Sommerfeld Diffraction Library

This Python library calculates light diffraction using the Fast-Fourier-Transform-based Direct Integration (FFT-DI) method from the paper "Fast-Fourier-transform based numerical integration method for the Rayleigh-Sommerfeld diffraction formula" by Shen and Wang.

## Installation

To install the library, clone the repository and install it using pip:

```bash
git clone <repository-url>
cd vibecoded
pip install -e .
```

## Usage

Here is a basic example of how to use the library to propagate a wave field:

```python
import numpy as np
import matplotlib.pyplot as plt
from vibecoded.rayleigh_sommerfeld import RayleighSommerfeld
from vibecoded.apertures import circular_aperture

# Parameters
N = 201  # Number of samples (must be odd for Simpson's rule)
wavelength = 633e-9  # Wavelength of light
aperture_diameter = 1e-3  # 1 mm
dx = aperture_diameter * 2 / N # Sampling interval
dy = dx
z = 0.1  # Propagation distance

# Create a circular aperture using the apertures module
U_initial = circular_aperture(N, aperture_diameter, dx)

# Create a RayleighSommerfeld instance
rs = RayleighSommerfeld(U_initial, wavelength, dx, dy)

# Propagate the field
U_final = rs.propagate(z, use_simpson=True)

# Calculate intensity
I_final = np.abs(U_final)**2

# Plot the results
plt.imshow(I_final, cmap='hot')
plt.show()
```

## Creating Apertures

The `vibecoded.apertures` module provides functions to create different types of apertures.

### Circular Aperture

To create a circular aperture, use the `circular_aperture` function:

```python
from vibecoded.apertures import circular_aperture

N = 201
aperture_diameter = 1e-3
dx = aperture_diameter * 2 / N

U_initial = circular_aperture(N, aperture_diameter, dx)
```

### N-Slits Aperture

To create an aperture with multiple slits, use the `n_slits_aperture` function:

```python
from vibecoded.apertures import n_slits_aperture

N = 201
slit_width = 10
slit_height = 100
n_slits = 5
separation = 30
dx = 1e-5

U_initial = n_slits_aperture(N, slit_width, slit_height, n_slits, separation, dx)
```# vibe-FFT-DI
