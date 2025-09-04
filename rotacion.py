import numpy as np

def rot_x(x: float, y: float, z: float, theta: float) -> np.ndarray:
    """
    Descripcion
    Realiza la rotación de un punto en el espacio tridimensional alrededor del eje X.

    Parameters:
        x (float): coordenada X del punto original.
        y (float): coordenada Y del punto original.
        z (float): coordenada Z del punto original.
        theta (float): ángulo de rotación en grados.

    Returns:
        numpy.ndarray: vector rotado como un arreglo de 3 elementos [x', y', z'].
    """
    ang = np.radians(theta)
    R = np.array([
        [1, 0, 0],
        [0, np.cos(ang), -np.sin(ang)],
        [0, np.sin(ang),  np.cos(ang)]
    ])
    p = np.array([x, y, z])
    return R @ p


def rot_y(x: float, y: float, z: float, theta: float) -> np.ndarray:
    """
    Descripcion
    Realiza la rotación de un punto en el espacio tridimensional alrededor del eje Y.

    Parameters:
        x (float): coordenada X del punto original.
        y (float): coordenada Y del punto original.
        z (float): coordenada Z del punto original.
        theta (float): ángulo de rotación en grados.

    Returns:
        numpy.ndarray: vector rotado como un arreglo de 3 elementos [x', y', z'].
    """
    ang = np.radians(theta)
    R = np.array([
        [ np.cos(ang), 0, np.sin(ang)],
        [ 0, 1, 0],
        [-np.sin(ang), 0, np.cos(ang)]
    ])
    p = np.array([x, y, z])
    return R @ p


def rot_z(x: float, y: float, z: float, theta: float) -> np.ndarray:
    """
    Descripcion
    Realiza la rotación de un punto en el espacio tridimensional alrededor del eje Z.

    Parameters:
        x (float): coordenada X del punto original.
        y (float): coordenada Y del punto original.
        z (float): coordenada Z del punto original.
        theta (float): ángulo de rotación en grados.

    Returns:
        numpy.ndarray: vector rotado como un arreglo de 3 elementos [x', y', z'].
    """
    ang = np.radians(theta)
    R = np.array([
        [np.cos(ang), -np.sin(ang), 0],
        [np.sin(ang),  np.cos(ang), 0],
        [0, 0, 1]
    ])
    p = np.array([x, y, z])
    return R @ p


def rotar(x: float, y: float, z: float, theta: float, axis: str) -> np.ndarray:
    """
    Descripcion
    Realiza la rotación de un punto en el espacio tridimensional alrededor del eje especificado.

    Parameters:
        x (float): coordenada X del punto original.
        y (float): coordenada Y del punto original.
        z (float): coordenada Z del punto original.
        theta (float): ángulo de rotación en grados.
        axis (str): eje de rotación; puede tomar valor 'x', 'y' o 'z' (no sensible a mayúsculas).

    Returns:
        numpy.ndarray: vector rotado como un arreglo de 3 elementos [x', y', z'].

    Raises:
        ValueError: si el valor de axis no es 'x', 'y' o 'z'.
    """
    eje = axis.lower()
    if eje == 'x':
        return rot_x(x, y, z, theta)
    elif eje == 'y':
        return rot_y(x, y, z, theta)
    elif eje == 'z':
        return rot_z(x, y, z, theta)
    else:
        raise ValueError("Eje inválido. Debe ser 'x', 'y' o 'z'.")


if __name__ == "__main__":
    print("=== Rotación de un punto en 3D ===")
    try:
        # Entrada del usuario
        x = float(input("Ingresa la coordenada X: "))
        y = float(input("Ingresa la coordenada Y: "))
        z = float(input("Ingresa la coordenada Z: "))
        theta = float(input("Ingresa el ángulo en grados: "))
        axis = input("Ingresa el eje de rotación (x, y, z): ")

        # Llamada a la función rotar
        resultado = rotar(x, y, z, theta, axis)
        print(f"\nPunto original: ({x}, {y}, {z})")
        print(f"Ángulo: {theta}° sobre el eje {axis.upper()}")
        print(f"Punto rotado: {resultado}")
    except ValueError as e:
        print(f"Error: {e}")
