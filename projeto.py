"""Geopandas"""
!pip install geopandas

import geopandas as gpd

"""Download e upload de setores censitários do rj:
[SITE DO IBGE](https://ftp.ibge.gov.br/Censos/Censo_Demografico_2022/Agregados_por_Setores_Censitarios_preliminares/malha_com_atributos/setores/gpkg/UF/
)"""
from google.colab import drive
drive.mount('/content/drive')

'''Ler uma camada vetorial '''
RJ = gpd.read_file('/content/RJ_Malha_Preliminar_2022.gpkg')

'''Visualizar os dados'''
RJ.plot()

'''Nomes das colunas (séries)'''
RJ.columns

'''Exibir valores únicos de uma coluna (série)'''
RJ['NM_MESO'].unique()

'''Remover colunas'''
RJ = RJ.drop(columns=['CD_CONCURB',	'NM_CONCURB'])

'''Selecionar apenas algumas colunas'''
RJ_select = RJ[['CD_SETOR','AREA_KM2','v0001','NM_MESO','geometry']]

RJ_select.head()

'''Alterar tipo da coluna para o tipo numérico'''
RJ_select['pop'] = RJ_select['v0001'].astype(int)

RJ_select.info()

'''Calculando densidade demográfica''' 
RJ_select['dens_demo'] = RJ_select['pop']/RJ_select['AREA_KM2']

RJ_select.head()

'''Filtrar linhas'''
RJ_filtrado = RJ_select[RJ_select['NM_MESO'] == "Sul Fluminense"]
RJ_filtrado.head()

RJ_filtrado.plot()

'''Filtrar linhas'''
RJ_filtrado = RJ_select[RJ_select['NM_MESO'] != "Sul Fluminense"]
RJ_filtrado.head()

RJ_filtrado.plot()

"""Gráfico de população por mesorregião"""

'''Agrupar por 'NM_MESO' e somar a população (pop)'''
populacao_por_mesorregiao = RJ_select.groupby('NM_MESO')['pop'].sum() 


import matplotlib.pyplot as plt

'''Criar o gráfico de barras'''
plt.figure(figsize=(2, 2))  # Define o tamanho da figura
populacao_por_mesorregiao.plot(kind='barh') #pie, bar, barh, area, box, hist...

'''Mostrar o gráfico'''
plt.show()

'''ordenar por valores'''
populacao_por_mesorregiao.sort_values(ascending=False)

plt.figure(figsize=(2, 2))  # Define o tamanho da figura
populacao_por_mesorregiao.sort_values(ascending=True).plot(kind='barh')

plt.show()

'''Elementos textuais'''
plt.figure(figsize=(6, 4))
populacao_por_mesorregiao.sort_values(ascending=True).plot(kind='barh')

'''Adicionar títulos e rótulos'''
plt.title('População por Mesorregião (RJ)')
plt.ylabel('Mesorregião')
plt.xlabel('População Total')

plt.show()

"""### Mapa de mesorregiões (qualitativo)"""

#plt.figure(figsize=(6, 6))
fig, ax = plt.subplots(1, 1, figsize=(8, 8))
RJ_select.plot(ax=ax, column='NM_MESO', legend=True)

plt.show()

fig, ax = plt.subplots(1, 1, figsize=(8, 8))

RJ_select.plot(ax=ax, column='NM_MESO', legend=True, cmap="Dark2")

plt.show()

"""Mapa de densidade demográfica (quantitativo)"""

!pip install mapclassify

import mapclassify as mc

mc.classifiers.CLASSIFIERS

fig, ax = plt.subplots(1, 1, figsize=(10, 10))

RJ_select.plot(ax=ax, column='dens_demo', scheme='Quantiles', k=6, cmap='Reds', legend=True, edgecolor='none')

'''Adicionar títulos e rótulos'''
plt.title('Mapa de densidade demográfica do Rio de Janeiro', fontsize=16)
plt.ylabel('Latitude')
plt.xlabel('Longitude')

plt.show()

'''Salvar a figura como JPEG'''
fig.savefig('/content/drive/MyDrive/CURSOS ONLINE/Python Gis/RJ_mapa.png', format='png')

# Loop com a camada atual
for valores in RJ_select['NM_MESO']:
    print(valores)

# Loop com a camada atual
for valores in RJ_select['NM_MESO'].unique():
    print(valores)

for valores in RJ_select['NM_MESO'].unique():
  RJ_filtrado = RJ_select[RJ_select['NM_MESO'] == valores]
  print(RJ_filtrado.head(1))

for valores in RJ_select['NM_MESO'].unique():
  RJ_filtrado = RJ_select[RJ_select['NM_MESO'] == valores]
  fig, ax = plt.subplots(1, 1, figsize=(10, 10))

  RJ_filtrado.plot(ax=ax, column='dens_demo', scheme='Quantiles', k=8, cmap='Reds', legend=True, edgecolor='none')

# Adicionar títulos e rótulos
  plt.title('Mapa de densidade demográfica do Rio de Janeiro', fontsize=16)
  plt.ylabel('Latitude')
  plt.xlabel('Longitude')

  plt.show()

for valores in RJ_select['NM_MESO'].unique():
  RJ_filtrado = RJ_select[RJ_select['NM_MESO'] == valores]

  #plotagem do mapa
  fig, ax = plt.subplots(1, 1, figsize=(10, 10))
  RJ_filtrado.plot(ax=ax, column='dens_demo', scheme='Quantiles', k=8, cmap='viridis', legend=True, edgecolor='none')

  # Adicionar títulos e rótulos
  plt.title("Mapa de densidade demográfica - " + valores, fontsize=16)
  plt.ylabel('Latitude')
  plt.xlabel('Longitude')

  plt.show()

for valores in RJ_select['NM_MESO'].unique():
  RJ_filtrado = RJ_select[RJ_select['NM_MESO'] == valores]

  #plotagem do mapa
  fig, ax = plt.subplots(1, 1, figsize=(10, 10))
  RJ_filtrado.plot(ax=ax, column='dens_demo', scheme='Quantiles', k=8, cmap='viridis', legend=True, edgecolor='none')

  # Adicionar títulos e rótulos
  plt.title("Mapa de densidade demográfica - " + valores, fontsize=16)
  plt.ylabel('Latitude')
  plt.xlabel('Longitude')

  plt.show()

  # Salvar mapa
  nome_arquivo = "/content/mapa_" + valores + ".jpg"
  fig.savefig(nome_arquivo, format='jpeg')