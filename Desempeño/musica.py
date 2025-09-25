import random
from datetime import datetime, timedelta

# Función para generar fechas aleatorias en 2025
def fecha_aleatoria_2025():
    inicio = datetime(2025, 1, 1)
    fin = datetime(2025, 12, 31)
    return inicio + timedelta(days=random.randint(0, 364))

# Listas base
tipos_contenido = ['Música', 'Podcast', 'Audiolibro']
generos_musica = ['Pop', 'Rock', 'Indie', 'Electrónica']
generos_otros = ['Tecnología', 'Comedia', 'Ciencia Ficción', 'Noticias']
dispositivos = ['Móvil', 'Escritorio', 'Tablet', 'Smart TV']
planes = ['Gratuito', 'Premium', 'Familiar']

# Generar los datos
reproducciones = []

for _ in range(50):
    tipo = random.choice(tipos_contenido)
    genero = random.choice(generos_musica if tipo == 'Música' else generos_otros)
    fila = {
        'ID_Usuario': random.randint(1000, 1100),
        'Tipo_Contenido': tipo,
        'Genero': genero,
        'Fecha': fecha_aleatoria_2025().date(),
        'Minutos_Reproducidos': round(random.uniform(1.0, 240.0), 2),
        'Dispositivo': random.choice(dispositivos),
        'Plan_Suscripcion': random.choice(planes),
        'Rating_Usuario': round(random.uniform(1.0, 5.0), 1)
    }
    reproducciones.append(fila)

df_reproducciones = pd.DataFrame(reproducciones)

# Introducir 15% de valores nulos en 'Rating_Usuario'
num_nulos = int(0.15 * len(df_reproducciones))
indices_nulos = random.sample(range(len(df_reproducciones)), num_nulos)
df_reproducciones.loc[indices_nulos, 'Rating_Usuario'] = np.nan

# Mostrar las primeras 5 filas
print(df_reproducciones.head())
