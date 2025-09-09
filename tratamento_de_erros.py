# Python | Tratamento de erros

# google Colab

credito = {'123': 750, '456': 812, '789': 980}

for chave, valor in credito.items():
print(f'Para o documento {chave}, o valor do escore de crédito é {valor}.')

def pi() -> float: 
return 3.14159265359

pi = pi()
print(pi)



emails = ['andre.perez@gmail.com', 'andre.perez@live.com', 'andre.perez@yahoo.com']

provedor_da_google = lambda email: 'gmail' in email

emails_google = filter(provedor_da_google, emails)
print(list(emails_google))


%%writefile credito.csv
id_vendedor,valor_emprestimos,quantidade_emprestimos,data
104271,448.0,1,20161208
21476,826.7,3,20161208
87440,313.6,3,20161208
15980,808.0,6,20161208
215906,2212.0,5,20161208
33696,2771.3,2,20161208
33893,2240.0,3,20161208
214946,"4151.0",18,20161208
123974,2021.95,2,20161208
225870,4039.0,2,20161208



def valor_total_emprestimo(valor: float, quantidade: int) -> float:
  return valor * quantidade

emprestimos = []

with open(file='./credito.csv', mode='r', encoding='utf8') as fp:
fp.readline() # cabeçalho
linha = fp.readline()
while linha:
    linha_emprestimo = {}
    linha_elementos = linha.strip().split(sep=',')
    linha_emprestimo['id_vendedor'] = linha_elementos[0]
    try:
    linha_emprestimo["valor_emprestimos"] = float(linha_elementos[1])
    except ValueError:
    linha_emprestimo["valor_emprestimos"] = float(linha_elementos[1].replace("\"", ""))
    linha_emprestimo['quantidade_emprestimos'] = int(linha_elementos[2])
    linha_emprestimo['data'] = linha_elementos[3]
    emprestimos.append(linha_emprestimo)
    linha = fp.readline()
    
    
    emprestimos_total = []
for emprestimo in emprestimos:
valor_total = valor_total_emprestimo(
    valor=emprestimo['valor_emprestimos'],
    quantidade=emprestimo['quantidade_emprestimos']
)
emprestimos_total.append({emprestimo['id_vendedor']: valor_total})

for emprestimo_total in emprestimos_total:
print(emprestimo_total)