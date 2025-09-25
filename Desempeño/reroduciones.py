# Convertir minutos a horas
df_reproducciones['Horas_Reproducidas'] = df_reproducciones['Minutos_Reproducidos'] / 60

# Agrupar por Plan_Suscripcion
rendimiento_planes = df_reproducciones.groupby('Plan_Suscripcion').agg({
    'Horas_Reproducidas': 'sum',
    'Rating_Usuario': 'mean'
}).sort_values(by='Horas_Reproducidas', ascending=False)

print(rendimiento_planes)
generos_populares = df_reproducciones.groupby('Genero')['Horas_Reproducidas'].sum().sort_values(ascending=False).head(3)
print(generos_populares)
nicho = df_reproducciones[
    (df_reproducciones['Plan_Suscripcion'] == 'Premium') &
    (df_reproducciones['Tipo_Contenido'] == 'Podcast') &
    (df_reproducciones['Dispositivo'] == 'Móvil') &
    (df_reproducciones['Rating_Usuario'].notna())
]

print(nicho)
