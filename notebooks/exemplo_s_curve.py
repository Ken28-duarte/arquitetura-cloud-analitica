# Exemplo para carregar s-curve no notebook (save as notebooks/exemplo_s_curve.py)
import pandas as pd
from pathlib import Path
p = Path("outputs")
print(list(p.glob("s_curve_*.csv")))
