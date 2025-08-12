import numpy as np

def circular_aperture(grid_size, aperture_diameter, dx):
    """
    Creates a circular aperture.

    Args:
        grid_size (int): The size of the grid (N x N).
        aperture_diameter (float): The diameter of the aperture.
        dx (float): The sampling interval.

    Returns:
        np.ndarray: A 2D NumPy array representing the circular aperture.
    """
    if not isinstance(grid_size, int) or grid_size <= 0:
        raise ValueError("grid_size must be a positive integer.")
    if not isinstance(aperture_diameter, (int, float)) or aperture_diameter <= 0:
        raise ValueError("aperture_diameter must be a positive number.")
    if not isinstance(dx, (int, float)) or dx <= 0:
        raise ValueError("dx must be a positive number.")

    x = (np.arange(grid_size) - grid_size // 2) * dx
    y = (np.arange(grid_size) - grid_size // 2) * dx
    X, Y = np.meshgrid(x, y)
    R = np.sqrt(X**2 + Y**2)

    aperture = np.zeros((grid_size, grid_size), dtype=np.complex128)
    aperture[R <= aperture_diameter / 2] = 1
        
    return aperture

def n_slits_aperture(grid_size, slit_width, slit_height, n_slits, separation, dx):
    """
    Creates an aperture with N slits.

    Args:
        grid_size (int): The size of the grid (N x N).
        slit_width (float): The width of each slit in pixels.
        slit_height (float): The height of each slit in pixels.
        n_slits (int): The number of slits.
        separation (float): The distance between the centers of adjacent slits in pixels.
        dx (float): The sampling interval.

    Returns:
        np.ndarray: A 2D NumPy array representing the N-slit aperture.
    """
    if not isinstance(grid_size, int) or grid_size <= 0:
        raise ValueError("grid_size must be a positive integer.")
    if not isinstance(slit_width, (int, float)) or slit_width <= 0:
        raise ValueError("slit_width must be a positive number.")
    if not isinstance(slit_height, (int, float)) or slit_height <= 0:
        raise ValueError("slit_height must be a positive number.")
    if not isinstance(n_slits, int) or n_slits <= 0:
        raise ValueError("n_slits must be a positive integer.")
    if not isinstance(separation, (int, float)) or separation <= 0:
        raise ValueError("separation must be a positive number.")
    if not isinstance(dx, (int, float)) or dx <= 0:
        raise ValueError("dx must be a positive number.")

    aperture = np.zeros((grid_size, grid_size), dtype=np.complex128)
    
    total_width = (n_slits - 1) * separation
    start_x = -total_width / 2

    for i in range(n_slits):
        center_x = start_x + i * separation
        x_start = int(grid_size/2 + center_x - slit_width/2)
        x_end = int(grid_size/2 + center_x + slit_width/2)
        y_start = int(grid_size/2 - slit_height/2)
        y_end = int(grid_size/2 + slit_height/2)
        aperture[y_start:y_end, x_start:x_end] = 1

    return aperture

def fresnel_lens_aperture(grid_size, focal_length, wavelength, dx):
    """
    Creates a Fresnel lens aperture.

    Args:
        grid_size (int): The size of the grid (N x N).
        focal_length (float): The focal length of the lens.
        wavelength (float): The wavelength of the light.
        dx (float): The sampling interval.

    Returns:
        np.ndarray: A 2D NumPy array representing the Fresnel lens aperture.
    """
    if not isinstance(grid_size, int) or grid_size <= 0:
        raise ValueError("grid_size must be a positive integer.")
    if not isinstance(focal_length, (int, float)) or focal_length <= 0:
        raise ValueError("focal_length must be a positive number.")
    if not isinstance(wavelength, (int, float)) or wavelength <= 0:
        raise ValueError("wavelength must be a positive number.")
    if not isinstance(dx, (int, float)) or dx <= 0:
        raise ValueError("dx must be a positive number.")

    k = 2 * np.pi / wavelength
    x = (np.arange(grid_size) - grid_size // 2) * dx
    y = (np.arange(grid_size) - grid_size // 2) * dx
    X, Y = np.meshgrid(x, y)
    R_sq = X**2 + Y**2

    phase = -k * R_sq / (2 * focal_length)
    aperture = np.exp(1j * phase)

    # Binarize the phase for a binary Fresnel lens
    aperture[np.cos(phase) > 0] = 1
    aperture[np.cos(phase) <= 0] = -1

    return aperture
