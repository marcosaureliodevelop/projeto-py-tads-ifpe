import plotly.graph_objects as go
from functions.plot import download_data

df = download_data('NVDA')

df['MA9'] = df['Close'].rolling(9).mean()
df['MA72'] = df['Close'].rolling(72).mean()

fig = go.Figure()

# ALTERAÇOES FEITAS
# Período de 1 ano nos resultados do gráfico.
# Funções de .