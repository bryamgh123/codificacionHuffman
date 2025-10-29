# primero creamos el contador para las letras del texto
from collections import Counter
import pandas as pd

texto = """Lorem ipsum El dolor mismo es amado, la consecuencia de un amor del que nace el esfuerzo. Pero sucede que, para obtener algún beneficio, se soporta el trabajo y el dolor. Para evitar un mal mayor, a menudo tomamos decisiones difíciles. Quien evita el placer no lo hace porque odie la alegría, sino porque busca alcanzar algo más importante. Sin embargo, hay quienes, cegados por el deseo, no prevén las consecuencias y caen en el dolor y el sufrimiento que ellos mismos provocan."""

# Contar frecuencia de cada carácter
frecuencia = Counter(texto.lower())

# Ordenar por carácter
frecuencia_ordenada = dict(sorted(frecuencia.items(), key=lambda x: x[0]))

# Crear DataFrame y mostrarlo
df = pd.DataFrame(frecuencia_ordenada.items(), columns=["Carácter", "Frecuencia"])
print(df)


