# Convertir minutos a horas
df_reproducciones['Horas_Reproducidas'] = df_reproducciones['Minutos_Reproducidos'] / 60

# Agrupar por Plan_Suscripcion
rendimiento_planes = df_reproducciones.groupby('Plan_Suscripcion').agg({
    'Horas_Reproducidas': 'sum',
    'Rating_Usuario': 'mean'
}).sort_values(by='Horas_Reproducidas', ascending=False)

print(rendimiento_planes)
