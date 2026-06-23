from sklearn.tree import DecisionTreeClassifier

horario = {
    "madrugada": [0, 0, 0, 1],
    "manha": [0, 0, 1, 0],
    "tarde": [0, 1, 0, 0],
    "noite": [1, 0, 0, 0]
}
valores = {
    "superior_1000_reais": 1,
    "superior_10000_reais": 2,
    "superior_20000_reais":3,
    "menor_1000_reais": 0
}

local = {
    "internacional": 1,
    "nacional": 0
}
tipo_compra = {
    "online": 1,
    "aproximacao": 0
}
tentativas = {
    "superior_2": 1,
    "apenas_1": 0
}
X = []

y = []


for h in horario:
    for v in valores:
        for l in local:
            for t in tipo_compra:
                for tent in tentativas:                   
                        dados = [
                            horario[h],
                            valores[v],
                            local[l],
                            tipo_compra[t],
                            tentativas[tent]
                        ]
                        X.append(dados)
                        if(
                            h == 'madrugada' 
                            and l == 'internacional'
                            and t == 'online'
                            and tent == 'superior_2'
                        ):
                            y.append('fraude')
                        elif(
                            valores[v] >= 2
                            and l == 'internacional'
                            and tent == 'superior_2'
                        ):
                            y.append('fraude')
                        else:
                            y.append('não fraude')
modelo = DecisionTreeClassifier()
modelo.fit(X, y)
teste = modelo.predict([
    [
    horario['manha'],
    local['internacional'],
    tipo_compra['online'],
    tentativas['superior_2'],
    valores['superior_10000_reais']
    ]
])

print(teste)
                    

