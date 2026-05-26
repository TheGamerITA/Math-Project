import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Patch



valori = np.linspace(-8, 8, 400)
x, y = np.meshgrid(valori, valori)


rossa = x**2 + y**2 - 2 >= 0
blu = x + y + 2 <= 0
gialla = 3 * x**2 - 2 * y + 6 < 0


dominio = rossa & blu & gialla


angolo = np.linspace(0, 2 * np.pi, 400)
x_circonferenza = np.sqrt(2) * np.cos(angolo)
y_circonferenza = np.sqrt(2) * np.sin(angolo)


y_retta = -valori - 2


y_parabola = (3 / 2) * valori**2 + 3


fig = plt.figure(figsize=(14, 10))
fig.suptitle("Secondo sistema di disequazioni nel piano cartesiano", fontsize=16)

grafico_rosso = fig.add_subplot(2, 3, 1)
grafico_blu = fig.add_subplot(2, 3, 2)
grafico_giallo = fig.add_subplot(2, 3, 3)
grafico_sistema = fig.add_subplot(2, 1, 2)


grafico_rosso.contourf(x, y, rossa, levels=[0.5, 1], colors=["red"], alpha=0.45)
grafico_rosso.plot(x_circonferenza, y_circonferenza,
                   color="darkred", linestyle="-", linewidth=2)
grafico_rosso.set_title("x^2 + y^2 - 2 >= 0")

grafico_blu.contourf(x, y, blu, levels=[0.5, 1], colors=["royalblue"], alpha=0.45)
grafico_blu.plot(valori, y_retta, color="navy",
                 linestyle="-", linewidth=2)
grafico_blu.set_title("x + y + 2 <= 0")

grafico_giallo.contourf(x, y, gialla, levels=[0.5, 1], colors=["gold"], alpha=0.55)
grafico_giallo.plot(valori, y_parabola, color="darkgoldenrod",
                    linestyle="--", linewidth=2)
grafico_giallo.set_title("3x^2 - 2y + 6 < 0")


grafico_sistema.contourf(x, y, rossa, levels=[0.5, 1], colors=["red"], alpha=0.18)
grafico_sistema.contourf(x, y, blu, levels=[0.5, 1], colors=["royalblue"], alpha=0.18)
grafico_sistema.contourf(x, y, gialla, levels=[0.5, 1], colors=["gold"], alpha=0.22)

if np.any(dominio):
    grafico_sistema.contourf(x, y, dominio, levels=[0.5, 1],
                             colors=["limegreen"], alpha=0.75)
    grafico_sistema.set_title("Dominio del sistema: zona comune in verde")
else:
    grafico_sistema.set_title("Dominio del sistema: nessuna zona comune")

grafico_sistema.plot(x_circonferenza, y_circonferenza,
                     color="darkred", linestyle="-", linewidth=2)
grafico_sistema.plot(valori, y_retta, color="navy",
                     linestyle="-", linewidth=2)
grafico_sistema.plot(valori, y_parabola, color="darkgoldenrod",
                     linestyle="--", linewidth=2)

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
    Patch(color="red", alpha=0.45, label="x^2 + y^2 - 2 >= 0"),
    Patch(color="royalblue", alpha=0.45, label="x + y + 2 <= 0"),
    Patch(color="gold", alpha=0.55, label="3x^2 - 2y + 6 < 0"),
    Patch(color="limegreen", alpha=0.75, label="Dominio comune (vuoto)"),
]
grafico_sistema.legend(handles=legenda, loc="upper left",
                       bbox_to_anchor=(1.03, 1), borderaxespad=0)

plt.tight_layout(rect=[0, 0, 0.80, 0.96])
plt.show()
