⚙️ Tecnologias UtilizadasO código utiliza as seguintes bibliotecas fundamentais do ecossistema de Data Science em Python:pandas: Para manipulação e leitura do arquivo de dados (dados.csv).scikit-learn (sklearn): A biblioteca padrão para Machine Learning em Python. Especificamente, o módulo linear_model.LinearRegression é usado para construir e treinar o modelo.matplotlib: Para visualização gráfica dos dados e da linha de regressão.

🚀 Como Executar o ProjetoPré-requisitos: Certifique-se de ter o Python e as bibliotecas acima instaladas. Você pode instalá-las via pip:Bashpip install pandas scikit-learn matplotlib
Arquivos: O projeto requer dois arquivos principais na mesma pasta:regressao_linear.py (O código principal)dados.csv (O conjunto de dados, que deve conter colunas com as horas de estudo e as notas).Execução: Execute o arquivo Python a partir do seu terminal:Bashpython regressao_linear.py

💻 Visão Geral do CódigoO script realiza os seguintes passos principais:Carregamento de Dados: Lê o arquivo dados.csv usando o pandas.Definição de Variáveis: Separa os dados em variável independente (X, horas_estudo) e variável dependente (Y, nota).Treinamento do Modelo: Instancia e treina o modelo de LinearRegression com os dados de X e Y.Exibição dos Parâmetros: Imprime os valores do coeficiente angular (modelo.coef_) e da interceptação (modelo.intercept_), que definem a linha de regressão $y = \beta_0 + \beta_1 x$.Previsão: Utiliza o modelo treinado para prever a nota de um novo valor de horas de estudo (no exemplo, 9 horas).Visualização: Gera um gráfico que exibe os pontos de dados originais (plt.scatter) e a linha de regressão ajustada (plt.plot), permitindo uma análise visual da qualidade do modelo.💡 Estrutura do CódigoPythonfrom sklearn.linear_model import LinearRegression
import pandas as pd
import matplotlib.pyplot as plt

# 1. Carregamento de Dados
df_dados = pd.read_csv('dados.csv')



# 2. Definição de Variáveis
x_independente = df_dados[("horas_estudo")]
y_dependente = df_dados[("nota")]

# 3. Treinamento do Modelo
modelo = LinearRegression()
modelo.fit(x_independente,y_dependente)


# 5. Previsão
nova_hora = [[9]]
prever = modelo.predict(nova_hora)

# 6. Visualização
plt.plot(df_dados["horas_estudo"], modelo.predict(x_independente))
plt.scatter(df_dados["horas_estudo"], df_dados['nota'])
plt.show()
