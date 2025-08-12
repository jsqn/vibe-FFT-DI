import numpy as np

class RayleighSommerfeld:
    """
    A class to calculate light diffraction using the FFT-DI Rayleigh-Sommerfeld method.
    """
    def __init__(self, aperture, wavelength, dx, dy):
        """
        Initializes the RayleighSommerfeld calculator.

        Args:
            aperture (np.ndarray): A 2D NumPy array (N x N) representing the complex amplitude of the light field at the aperture plane (z=0).
            wavelength (float): The wavelength of the light.
            dx (float): The sampling interval in the x direction at the aperture plane.
            dy (float): The sampling interval in the y direction at the aperture plane.
        """
        if not isinstance(aperture, np.ndarray) or aperture.ndim != 2:
            raise ValueError("Aperture must be a 2D NumPy array.")
        if not isinstance(wavelength, (int, float)) or wavelength <= 0:
            raise ValueError("Wavelength must be a positive number.")
        if not isinstance(dx, (int, float)) or dx <= 0:
            raise ValueError("dx must be a positive number.")
        if not isinstance(dy, (int, float)) or dy <= 0:
            raise ValueError("dy must be a positive number.")

        self.U_initial = aperture
        self.wavelength = wavelength
        self.dx = dx
        self.dy = dy
        self.N = aperture.shape[0]
        self.k = 2 * np.pi / wavelength

    def impulse_response(self, z, N):
        """
        Calculates the impulse response matrix H.

        Args:
            z (float): The propagation distance to the observation plane.
            N (int): The size of the initial field.

        Returns:
            np.ndarray: The impulse response matrix H.
        """
        M = 2 * N - 1
        x = np.arange(-N + 1, N) * self.dx
        y = np.arange(-N + 1, N) * self.dy
        X, Y = np.meshgrid(x, y)

        r = np.sqrt(X**2 + Y**2 + z**2)
        
        # The impulse response function g(x, y, z) from Eq. (7)
        g = (1 / (2 * np.pi)) * (np.exp(1j * self.k * r) / r) * (z / r) * (1 / r - 1j * self.k)
        
        return g

    def propagate(self, z, use_simpson=False):
        """
        Calculates the diffracted field at a distance z.

        Args:
            z (float): The propagation distance to the observation plane.
            use_simpson (bool): Whether to use Simpson's rule for improved accuracy.

        Returns:
            np.ndarray: The complex field at the observation plane.
        """
        if not isinstance(z, (int, float)) or z <= 0:
            raise ValueError("Propagation distance z must be a positive number.")

        N = self.N
        U_initial = self.U_initial.copy()

        if use_simpson:
            if N % 2 == 0:
                raise ValueError("Simpson's rule requires an odd number of samples (N).")
            
            # Create Simpson's rule weight matrix W
            w = np.ones(N)
            w[1::2] = 4
            w[2:-1:2] = 2
            W = np.outer(w, w) * (1/9) # (1/3 * 1/3)
            U_initial *= W

        # Zero-padding the initial field
        M = 2 * N - 1
        U_padded = np.zeros((M, M), dtype=np.complex128)
        U_padded[0:N, 0:N] = U_initial

        # Construct the impulse response matrix H
        H = self.impulse_response(z, N)

        # Perform the FFTs
        FFT_U = np.fft.fft2(U_padded)
        FFT_H = np.fft.fft2(H) # ifftshift is needed here for correct convolution

        # Multiply in the frequency domain
        FFT_S = FFT_U * FFT_H

        # Perform the inverse FFT
        S = np.fft.ifft2(FFT_S)

        # Extract the final field and scale
        U_final = S[N - 1 : 2 * N - 1, N - 1 : 2 * N - 1] * self.dx * self.dy

        return U_final
