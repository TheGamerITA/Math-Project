import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Patch



valori = np.linspace(-8, 8, 400)
x, y = np.meshgrid(valori, valori)


rossa = 3 * x - 2 * y + 6 < 0
blu = x + y + 2 >= 0
gialla = x < 0


dominio = rossa & blu & gialla


y_confine_rosso = (3 * valori + 6) / 2
y_confine_blu = -valori - 2


fig = plt.figure(figsize=(14, 10))
fig.suptitle("Sistema di disequazioni nel piano cartesiano", fontsize=16)

grafico_rosso = fig.add_subplot(2, 3, 1)
grafico_blu = fig.add_subplot(2, 3, 2)
grafico_giallo = fig.add_subplot(2, 3, 3)
grafico_sistema = fig.add_subplot(2, 1, 2)


grafico_rosso.contourf(x, y, rossa, levels=[0.5, 1], colors=["red"], alpha=0.45)
grafico_rosso.plot(valori, y_confine_rosso, color="darkred",
                   linestyle="--", linewidth=2)
grafico_rosso.set_title("3x - 2y + 6 < 0")

grafico_blu.contourf(x, y, blu, levels=[0.5, 1], colors=["royalblue"], alpha=0.45)
grafico_blu.plot(valori, y_confine_blu, color="navy",
                 linestyle="-", linewidth=2)
grafico_blu.set_title("x + y + 2 >= 0")

grafico_giallo.contourf(x, y, gialla, levels=[0.5, 1], colors=["gold"], alpha=0.55)
grafico_giallo.axvline(0, color="darkgoldenrod",
                       linestyle="--", linewidth=2)
grafico_giallo.set_title("x < 0")


grafico_sistema.contourf(x, y, rossa, levels=[0.5, 1], colors=["red"], alpha=0.18)
grafico_sistema.contourf(x, y, blu, levels=[0.5, 1], colors=["royalblue"], alpha=0.18)
grafico_sistema.contourf(x, y, gialla, levels=[0.5, 1], colors=["gold"], alpha=0.22)
grafico_sistema.contourf(x, y, dominio, levels=[0.5, 1], colors=["limegreen"], alpha=0.75)

grafico_sistema.plot(valori, y_confine_rosso, color="darkred",
                     linestyle="--", linewidth=2)
grafico_sistema.plot(valori, y_confine_blu, color="navy",
                     linestyle="-", linewidth=2)
grafico_sistema.axvline(0, color="darkgoldenrod",
                        linestyle="--", linewidth=2)
grafico_sistema.set_title("Dominio del sistema: zona comune in verde")

for grafico in [grafico_rosso, grafico_blu, grafico_giallo, grafico_sistema]:
    grafico.set_xlim(-8, 8)
    grafico.set_ylim(-8, 8)
    grafico.set_xlabel("x")
    grafico.set_ylabel("y")
    grafico.axhline(0, color="black", linewidth=0.8)
    grafico.axvline(0, color="black", linewidth=0.8)
    grafico.grid(True, alpha=0.35)
    grafico.set_aspect("equal")

legenda = [
    Patch(color="red", alpha=0.45, label="3x - 2y + 6 < 0"),
    Patch(color="royalblue", alpha=0.45, label="x + y + 2 >= 0"),
    Patch(color="gold", alpha=0.55, label="x < 0"),
    Patch(color="limegreen", alpha=0.75, label="Dominio comune"),
]
grafico_sistema.legend(handles=legenda, loc="upper left",
                       bbox_to_anchor=(1.03, 1), borderaxespad=0)

plt.tight_layout(rect=[0, 0, 0.82, 0.96])
plt.show()
