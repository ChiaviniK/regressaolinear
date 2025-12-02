from sklearn.linear_model import LinearRegression
import pandas as pd
import matplotlib.pyplot as plt

df_dados = pd.read_csv('dados.csv')
print(df_dados) #exibe tudo
print(df_dados.head()) #exibe 5 linhas

x_independente = df_dados[("horas_estudo")]
y_dependente = df_dados[("nota")]

modelo = LinearRegression()

modelo.fit(x_independente,y_dependente)

print("coeficiente", modelo.coef_[0])
print("interceptação", modelo.intercept_)

nova_hora = [[9]] # anota o que quer prever

prever = modelo.predict(nova_hora)
print("Se você estudar", nova_hora, "sua nota vai ser de:", prever)

plt.plot(df_dados["horas_estudo"], modelo.predict(x_independente))
plt.scatter(df_dados["horas_estudo"], df_dados['nota'])

plt.show()