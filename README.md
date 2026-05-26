# Sistema di disequazioni in 3D

Questo programma Python mostra la grafica 3D del sistema:

```text
3x - 2y + 6 < 0      colore rosso
x + y + 2 >= 0       colore blu
x < 0                colore giallo
```

Il punto e virgola divide le disequazioni dello stesso sistema. La soluzione comune e' la parte che soddisfa tutte le condizioni contemporaneamente, evidenziata in verde.

## Avvio

```powershell
python sistema_disequazioni_3d.py
```

Se mancano le librerie:

```powershell
python -m pip install -r requirements.txt
```

Puoi cambiare la scala del grafico:

```powershell
python sistema_disequazioni_3d.py --limite 12 --punti 320
```
