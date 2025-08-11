import pandas as pd
from sklearn import tree
from sklearn import svm
from sklearn.metrics import accuracy_score
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
import matplotlib.pyplot as plt

df = pd.read_csv('controle_de_estoque_a.csv')
#Abaixo vamos transformar as colunas categóricas de entrada em: númericas.
#tratando coluna produtos.
df = pd.get_dummies(df, columns = ['produtos'])#ele mostra todos valores da coluna, como true, false
#abaixo transformarei true em 1, e false em 0.
df['produtos_carnehamburguer'] = df['produtos_carnehamburguer'].apply(lambda x: 1 if x == True else 0)
df['produtos_coca_cola_lt'] = df['produtos_coca_cola_lt'].apply(lambda x: 1 if x == True else 0)
df['produtos_guarana_lt'] = df['produtos_guarana_lt'].apply(lambda x: 1 if x == True else 0)
df['produtos_guaravita'] = df['produtos_guaravita'].apply(lambda x: 1 if x == True else 0)
df['produtos_linguiça_pct'] = df['produtos_linguiça_pct'].apply(lambda x: 1 if x == True else 0)
df['produtos_salsicha_pct'] = df['produtos_salsicha_pct'].apply(lambda x: 1 if x == True else 0)
#tratando coluna dia, transformando de categórico para númerico.
df = pd.get_dummies(df, columns = ['dia'])#ele mostra todos valores da coluna, como true, false
#abaixo transformarei true em 1, e false em 0.
df['dia_quarta'] = df['dia_quarta'].apply(lambda x: 1 if x == True else 0)
df['dia_quinta'] = df['dia_quinta'].apply(lambda x: 1 if x == True else 0)
df['dia_segunda'] = df['dia_segunda'].apply(lambda x: 1 if x == True else 0)
df['dia_sexta'] = df['dia_sexta'].apply(lambda x: 1 if x == True else 0)
df['dia_terça'] = df['dia_terça'].apply(lambda x: 1 if x == True else 0)
# definição dos dados de entrada X, de saída y, de treinamento e de teste
X = df.drop('comprar_produto', axis=1)
y = df['comprar_produto']
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size = 0.3, random_state = 1)

# aprendizado Árvore
clfarv = tree.DecisionTreeClassifier()
clfarv.fit(X_train, y_train)

#Aprendizado svm
clfsvm = svm.SVC(gamma = 'auto')
clfsvm.fit(X_train,y_train)

i=0
while True:

    print('*************************************************************************')
    print('* Bem vindo ao Software de Classificação Para Gerenciamento de Estoque! *')
    print('* Por favor escolha uma das opções abaixo:                              *')
    print('*************************************************************************\n')
    print('-----------------------------------------------------------')
    print('|       1 (Árvore de Decisão)                             |')
    print('|       2 (SVM)                                           |')
    print('|       3 (Finalizar Programa)                            |')
    print('|                                                         |')
    i= int(input('|   Digite aqui a opção escolhida: '))
    print('-----------------------------------------------------------\n')

    if i == 1:
        menu_arvore = 0
        while True:

            print('********************************************************************')
            print('* Você está no Menu da Árvore de decisão!                          *')
            print('* Por favor escolha uma das opções abaixo:                         *')
            print('********************************************************************\n')
            print('-----------------------------------------------------------')
            print('|       1 (Mostrar Desempenho da Árvore de Decisão)       |')
            print('|       2 (Mostrar Árvore de Decisão)                     |')
            print('|       3 (Fazer nova Classificação)                      |')
            print('|       4 (Voltar)                                        |')
            print('|                                                         |')
            menu_arvore = int(input('|   Digite aqui a opção escolhida: '))
            print('-----------------------------------------------------------\n')

            if menu_arvore == 1:
                # mostrar desempenho
                y_prediction = clfarv.predict(X_test)
                print('##############################################################')
                print(f'#       Acurácia para Árvore é: {accuracy_score(y_test, y_prediction)*100:.2f}%                       #')
                print('##############################################################\n')

            elif menu_arvore == 2:
                # mostrar árvore de decisão
                data_feature_names = ['quantidade_disponivel', 'demanda_diaria', 'prazo_recebimento',
                        'produtos_carnehamburguer', 'produtos_coca_cola_lt', 'produtos_guarana_lt',
                        'produtos_guaravita', 'produtos_linguiça_pct', 'produtos_salsicha_pct', 'dia_quarta', 'dia_quinta',
                        'dia_segunda', 'dia_sexta', 'dia_terça']
                data_class_names = ['nao','sim']
                tree.plot_tree(clfarv, feature_names = data_feature_names,
                               class_names= data_class_names, filled = True)
                plt.show()

            elif menu_arvore == 3:

                while True:

                    print('**********************************************************************')
                    print('* Vamos fazer uma nova classificação usando Árvore de Decisão!       *')
                    print('**********************************************************************\n')
                    print('**********************************************************************')
                    print('* Por favor escolha um dos produtos abaixo:                          *')
                    print('**********************************************************************\n')
                    print('-----------------------------------------------------------')
                    print('|       (1) Carne de hamburguer                           |')
                    print('|       (2) Coca cola lata                                |')
                    print('|       (3) Guarana lata                                  |')
                    print('|       (4) Guaravita                                     |')
                    print('|       (5) Linguiça                                      |')
                    print('|       (6) Salsicha                                      |')
                    print('|                                                         |')
                    entrada4 = int(input('|   Digite aqui o número do produto escolhido: '))
                    print('-----------------------------------------------------------')

                    if entrada4 == 1:
                        entrada5 = 0
                        entrada6 = 0
                        entrada7 = 0
                        entrada8 = 0
                        entrada9 = 0
                        break
                    elif entrada4 == 2:
                        entrada4 = 0
                        entrada5 = 1
                        entrada6 = 0
                        entrada7 = 0
                        entrada8 = 0
                        entrada9 = 0
                        break
                    elif entrada4 == 3:
                        entrada4 = 0
                        entrada5 = 0
                        entrada6 = 1
                        entrada7 = 0
                        entrada8 = 0
                        entrada9 = 0
                        break
                    elif entrada4 == 4:
                        entrada4 = 0
                        entrada5 = 0
                        entrada6 = 0
                        entrada7 = 1
                        entrada8 = 0
                        entrada9 = 0
                        break
                    elif entrada4 == 5:
                        entrada4 = 0
                        entrada5 = 0
                        entrada6 = 0
                        entrada7 = 0
                        entrada8 = 1
                        entrada9 = 0
                        break
                    elif entrada4 == 6:
                        entrada4 = 0
                        entrada5 = 0
                        entrada6 = 0
                        entrada7 = 0
                        entrada8 = 0
                        entrada9 = 1
                        break
                    else:
                        print('*************************************************************')
                        print('* Opção Inválida, por favor escolha um número válido. (1-6) *')
                        print('*************************************************************-\n')

                while True:

                    print('***********************************************************')
                    print('*    Por favor escolha o dia da Semana:                   *')
                    print('***********************************************************\n')
                    print('-----------------------------------------------------------')
                    print('|       (1) Segunda-feira                                 |')
                    print('|       (2) Terça-feira                                   |')
                    print('|       (3) Quarta-feira                                  |')
                    print('|       (4) Quinta-feira                                  |')
                    print('|       (5) Sexta-feira                                   |')
                    print('|                                                         |')
                    entrada10 = int(input('| Digite aqui o número correspondente ao dia: '))
                    print('-----------------------------------------------------------')
                    if entrada10 == 1:
                        entrada10 = 0
                        entrada11 = 0
                        entrada12 = 1
                        entrada13 = 0
                        entrada14 = 0
                        break
                    elif entrada10 == 2:
                        entrada10 = 0
                        entrada11 = 0
                        entrada12 = 0
                        entrada13 = 0
                        entrada14 = 1
                        break
                    elif entrada10 == 3:
                        entrada10 = 1
                        entrada11 = 0
                        entrada12 = 0
                        entrada13 = 0
                        entrada14 = 0
                        break
                    elif entrada10 == 4:
                        entrada10 = 0
                        entrada11 = 1
                        entrada12 = 0
                        entrada13 = 0
                        entrada14 = 0
                        break
                    elif entrada10 == 5:
                        entrada10 = 0
                        entrada11 = 0
                        entrada12 = 0
                        entrada13 = 1
                        entrada14 = 0
                        break

                    else:
                        print('*************************************************************')
                        print('* Opção Inválida, por favor escolha um número válido. (1-5) *')
                        print('*************************************************************\n')

                entrada1 = int(input('| Informe a quantidade disponível em estoque: '))
                entrada2 = int(input('| Informe a demanda diária: '))
                entrada3 = int(input('| Informe o prazo para recebimento do produto: '))
                print('-----------------------------------------------------------\n')

                df_para_classificar = pd.DataFrame(
                      [[entrada1, entrada2, entrada3, entrada4, entrada5, entrada6, entrada7,
                      entrada8, entrada9, entrada10, entrada11, entrada12, entrada13, entrada14 ]],
                      columns= ['quantidade_disponivel', 'demanda_diaria', 'prazo_recebimento',
                        'produtos_carnehamburguer', 'produtos_coca_cola_lt', 'produtos_guarana_lt',
                        'produtos_guaravita', 'produtos_linguiça_pct', 'produtos_salsicha_pct', 'dia_quarta',
                        'dia_quinta', 'dia_segunda', 'dia_sexta', 'dia_terça'])
                y_prediction = clfarv.predict(df_para_classificar)
                print('##################################################################################')
                print("# Com base na previsão da ÁRVORE, devo realizar compra do produto?  *", y_prediction,"*  #")
                print('##################################################################################\n')

            elif menu_arvore == 4:
                break
            else:

                print('*************************************************************')
                print('* Opção Inválida, por favor escolha um número válido. (1-4) *')
                print('* Vamos tentar Novamente.                                   *')
                print('*************************************************************\n')

    elif i == 2:

        menu_svm = 0
        while True:

            print('********************************************************************')
            print('* Você está no Menu SVM!                                           *')
            print('* Por favor escolha uma das opções abaixo:                         *')
            print('********************************************************************\n')
            print('-----------------------------------------------------------')
            print('|       1 (Mostrar Desempenho SVM)                        |')
            print('|       2 (Fazer nova Classificação SVM)                  |')
            print('|       3 (Voltar)                                        |')
            print('|                                                         |')
            menu_svm  = int(input('|   Digite aqui a opção escolhida: '))
            print('-----------------------------------------------------------\n')

            if menu_svm == 1:
                # mostrar desempenho SVM
                y_prediction = clfsvm.predict(X_test)
                print('##############################################################')
                print(f'#       Acurácia para SVM é: {accuracy_score(y_test, y_prediction)*100:.2f}%                          #')
                print('##############################################################\n')

            elif menu_svm == 2:

                while True:

                    print('**********************************************************************')
                    print('* Vamos fazer uma nova Classificação usando SVM!                     *')
                    print('**********************************************************************\n')
                    print('**********************************************************************')
                    print('* Por favor escolha um dos produtos abaixo:                          *')
                    print('**********************************************************************\n')
                    print('-----------------------------------------------------------')
                    print('|       (1) Carne de hamburguer                           |')
                    print('|       (2) Coca cola lata                                |')
                    print('|       (3) Guarana lata                                  |')
                    print('|       (4) Guaravita                                     |')
                    print('|       (5) Linguiça                                      |')
                    print('|       (6) Salsicha                                      |')
                    print('|                                                         |')
                    entrada4 = int(input('|   Digite aqui o número do produto escolhido: '))
                    print('-----------------------------------------------------------')

                    if entrada4 == 1:
                        entrada5 = 0
                        entrada6 = 0
                        entrada7 = 0
                        entrada8 = 0
                        entrada9 = 0
                        break
                    elif entrada4 == 2:
                        entrada4 = 0
                        entrada5 = 1
                        entrada6 = 0
                        entrada7 = 0
                        entrada8 = 0
                        entrada9 = 0
                        break
                    elif entrada4 == 3:
                        entrada4 = 0
                        entrada5 = 0
                        entrada6 = 1
                        entrada7 = 0
                        entrada8 = 0
                        entrada9 = 0
                        break
                    elif entrada4 == 4:
                        entrada4 = 0
                        entrada5 = 0
                        entrada6 = 0
                        entrada7 = 1
                        entrada8 = 0
                        entrada9 = 0
                        break
                    elif entrada4 == 5:
                        entrada4 = 0
                        entrada5 = 0
                        entrada6 = 0
                        entrada7 = 0
                        entrada8 = 1
                        entrada9 = 0
                        break
                    elif entrada4 == 6:
                        entrada4 = 0
                        entrada5 = 0
                        entrada6 = 0
                        entrada7 = 0
                        entrada8 = 0
                        entrada9 = 1
                        break
                    else:
                        print('*************************************************************')
                        print('* Opção Inválida, por favor escolha um número válido. (1-6) *')
                        print('*************************************************************-\n')

                while True:

                    print('***********************************************************')
                    print('*    Por favor escolha o dia da Semana:                   *')
                    print('***********************************************************\n')
                    print('-----------------------------------------------------------')
                    print('|       (1) Segunda-feira                                 |')
                    print('|       (2) Terça-feira                                   |')
                    print('|       (3) Quarta-feira                                  |')
                    print('|       (4) Quinta-feira                                  |')
                    print('|       (5) Sexta-feira                                   |')
                    print('|                                                         |')
                    entrada10 = int(input('| Digite aqui o número correspondente ao dia: '))
                    print('-----------------------------------------------------------')

                    if entrada10 == 1:
                        entrada10 = 0
                        entrada11 = 0
                        entrada12 = 1
                        entrada13 = 0
                        entrada14 = 0
                        break
                    elif entrada10 == 2:
                        entrada10 = 0
                        entrada11 = 0
                        entrada12 = 0
                        entrada13 = 0
                        entrada14 = 1
                        break
                    elif entrada10 == 3:
                        entrada10 = 1
                        entrada11 = 0
                        entrada12 = 0
                        entrada13 = 0
                        entrada14 = 0
                        break
                    elif entrada10 == 4:
                        entrada10 = 0
                        entrada11 = 1
                        entrada12 = 0
                        entrada13 = 0
                        entrada14 = 0
                        break
                    elif entrada10 == 5:
                        entrada10 = 0
                        entrada11 = 0
                        entrada12 = 0
                        entrada13 = 1
                        entrada14 = 0
                        break

                    else:

                        print('*************************************************************')
                        print('* Opção Inválida, por favor escolha um número válido. (1-5) *')
                        print('*************************************************************\n')

                entrada1 = int(input('| Informe a quantidade disponível em estoque: '))
                entrada2 = int(input('| Informe a demanda diária: '))
                entrada3 = int(input('| Informe o prazo para recebimento do produto: '))
                print('-----------------------------------------------------------\n')

                df_para_classificar = pd.DataFrame(
                      [[entrada1, entrada2, entrada3, entrada4, entrada5, entrada6, entrada7,
                      entrada8, entrada9, entrada10, entrada11, entrada12, entrada13, entrada14 ]],
                      columns= ['quantidade_disponivel', 'demanda_diaria', 'prazo_recebimento',
                        'produtos_carnehamburguer', 'produtos_coca_cola_lt', 'produtos_guarana_lt',
                        'produtos_guaravita', 'produtos_linguiça_pct', 'produtos_salsicha_pct', 'dia_quarta',
                        'dia_quinta', 'dia_segunda', 'dia_sexta', 'dia_terça'])
                y_prediction = clfsvm.predict(df_para_classificar)
                print('##################################################################################')
                print("# Com base na previsão da SVM, devo realizar compra do produto?  *", y_prediction,"*     #")
                print('##################################################################################\n')

            elif menu_svm == 3:
                break

            else:

                print('*************************************************************')
                print('* Opção Inválida, por favor escolha um número válido. (1-3) *')
                print('* Vamos tentar Novamente.                                   *')
                print('*************************************************************\n')

    elif i == 3:
        break

    else:
        
        print('*************************************************************')
        print('* Opção Inválida, por favor escolha um número válido. (1-3) *')
        print('* Vamos tentar Novamente.                                   *')
        print('*************************************************************\n')

print('************************************************************************')
print('* Você Finalizou o Programa !                                          *')
print('************************************************************************\n')
print('************************************************************************')
print('* Obrigado Por Utilizar o Nosso SOFTWARE de Gerenciamento de Estoque ! *')
print('************************************************************************\n')