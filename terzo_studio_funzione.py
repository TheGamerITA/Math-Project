import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Patch
from matplotlib.lines import Line2D


valori = np.linspace(-5, 5, 100)
x, y = np.meshgrid(valori, valori)

z = 4 / (x**2 + y**2 + 1)
derivata_x = -8 * x / (x**2 + y**2 + 1)**2
derivata_y = -8 * y / (x**2 + y**2 + 1)**2

fig = plt.figure(figsize=(12, 9))
grafico = fig.add_subplot(2, 1, 1, projection="3d")

grafico.plot_surface(x, y, z, color="royalblue", alpha=0.7, edgecolor="none")

grafico.contour(x, y, z, levels=[1, 2, 3], colors=["purple", "red", "black"],
                zdir="z", offset=0, linewidths=2)
grafico.scatter([0], [0], [4], color="magenta", s=45)

grafico.set_title("f(x, y) = 4 / (x^2 + y^2 + 1)      Dominio: R^2")
grafico.set_xlabel("x")
grafico.set_ylabel("y")
grafico.set_zlabel("z")
grafico.set_xlim(-5, 5)
grafico.set_ylim(-5, 5)
grafico.set_zlim(0, 4.5)
grafico.view_init(elev=25, azim=-60)

legenda = [
    Patch(color="royalblue", alpha=0.7, label="f(x, y)"),
    Line2D([0], [0], color="purple", linewidth=3, label="k = 1"),
    Line2D([0], [0], color="red", linewidth=3, label="k = 2"),
    Line2D([0], [0], color="black", linewidth=3, label="k = 3"),
    Line2D([0], [0], marker="o", color="magenta", linestyle="None", label="k = 4"),
    Line2D([0], [0], color="white", label="k = 0: vuoto"),
]
grafico.legend(handles=legenda, loc="upper left", bbox_to_anchor=(1.01, 1))

grafico_dx = fig.add_subplot(2, 2, 3, projection="3d")
grafico_dx.plot_surface(x, y, derivata_x, color="orange", edgecolor="none")
grafico_dx.set_title("df(x, y)/dx")
grafico_dx.set_xlabel("x")
grafico_dx.set_ylabel("y")
grafico_dx.set_zlabel("valore")
grafico_dx.set_xlim(-5, 5)
grafico_dx.set_ylim(-5, 5)
grafico_dx.view_init(elev=25, azim=-60)

grafico_dy = fig.add_subplot(2, 2, 4, projection="3d")
grafico_dy.plot_surface(x, y, derivata_y, color="seagreen", edgecolor="none")
grafico_dy.set_title("df(x, y)/dy")
grafico_dy.set_xlabel("x")
grafico_dy.set_ylabel("y")
grafico_dy.set_zlabel("valore")
grafico_dy.set_xlim(-5, 5)
grafico_dy.set_ylim(-5, 5)
grafico_dy.view_init(elev=25, azim=-60)

plt.tight_layout(rect=[0, 0, 0.86, 1])
plt.show()
