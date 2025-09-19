# -*- coding: utf-8 -*-
import re
import time

def buscas_binaria(lista, valor_buscas):
   
   # Registra o tempo inicial
   
    inicio = 0
    fim = len(lista) - 1
     # Inicia a busca binária
    while inicio <= fim:
        meio = (inicio + fim) // 2

        if lista[meio] == valor_buscas:
            print('Achou!')
            return meio  # Retorna o índice onde o número foi encontrado
        elif lista[meio] < valor_buscas: # se o número for menor, significa que o número está a direita
            inicio = meio + 1 # se for maior, significa que o número está a esquerda
        else:
            fim = meio - 1

    print("Número não encontrado.")
    return -1  # Retorna -1 se o número não for encontrado

inicio_tempo = time.perf_counter()
# Abrindo o arquivo e lendo o conteúdo
with open("dataset_ordenado_131072.txt", "r", encoding="utf-8") as f:
    conteudo = f.read()

# Convertendo os números do arquivo para uma lista de inteiros
numeros = [int(x) for x in re.findall(r'\d+', conteudo)]

# Número que você quer buscar
valor_buscas = 0

# Chama a função de busca binária
indice = buscas_binaria(numeros, valor_buscas)

fim_tempo = time.perf_counter()
                
temp = fim_tempo - inicio_tempo 
print("Tempo de execucao: {} segundos".format(temp))

# Verifica o índice retornado e imprime o resultado
if indice != -1:
    print("Elemento encontrado na posicao {}".format(indice))
else:
    print("Elemento não encontrado.")
