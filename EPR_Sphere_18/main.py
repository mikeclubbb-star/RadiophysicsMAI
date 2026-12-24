from pathlib import Path
import numpy as np

from reader import ParameterReader
from sphere import Sphere
from writer import XmlWriter
from plotter import Plotter


def main():
    folder = Path(__file__).parent
    reader = ParameterReader()
    diameter, f_min, f_max = reader.read(folder / "task_rcs_02.txt", 18)

    sphere = Sphere(diameter)
    # 1500 точек с учётом обеих границ. Шаг равен 10 МГц.
    frequencies = np.linspace(f_min, f_max, 1500)
    wavelengths, rcs_values = sphere.calculate(frequencies)

    writer = XmlWriter()
    writer.save(folder / "result.xml", frequencies, wavelengths, rcs_values)

    plotter = Plotter()
    plotter.show(frequencies, rcs_values, folder / "graph.png")


if __name__ == "__main__":
    main()
