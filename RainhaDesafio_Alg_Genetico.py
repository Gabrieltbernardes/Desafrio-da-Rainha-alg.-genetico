import random
import numpy as np
import matplotlib.pyplot as plt

# --- CONFIGURAÇÕES DO AG ---
N_QUEENS = 8      # Tamanho do tabuleiro (e número de rainhas)
TAMANHO_POPULACAO = 100 # Quantos indivíduos (tabuleiros) por geração
GERACOES = 3000        # Número máximo de tentativas (gerações)
TAXA_MUTACAO = 0.1     # 10% de chance de um filho sofrer mutação

# 1. CRIAR INDIVÍDUO (CROMOSSOMA)
# Representação: O índice é a coluna, o valor é a linha.
# Ex: [1, 3, 0, 2] -> Coluna 0 na linha 1, Coluna 1 na linha 3...
def criar_individuo():
    return [random.randint(0, N_QUEENS - 1) for _ in range(N_QUEENS)]

# 2. FUNÇÃO DE FITNESS (AVALIAÇÃO)
# Calcula quantos pares de rainhas estão se atacando.
# Queremos minimizar isso (ideal é 0).
def calcular_fitness(individuo):
    ataques = 0
    for i in range(len(individuo)):
        for j in range(i + 1, len(individuo)):
            # Verifica se estão na mesma linha
            if individuo[i] == individuo[j]:
                ataques += 1
            # Verifica diagonais (|x1 - x2| == |y1 - y2|)
            elif abs(individuo[i] - individuo[j]) == abs(i - j):
                ataques += 1
    return ataques

# 3. SELEÇÃO (TORNEIO)
# Escolhe os melhores pais para reproduzir
def selecao(populacao):
    pais = random.sample(populacao, 5) # Pega 5 aleatórios
    # Retorna aquele que tem MENOS ataques (menor fitness score)
    return min(pais, key=calcular_fitness)

# 4. CROSSOVER (CRUZAMENTO)
# Mistura genes de dois pais
def crossover(pai1, pai2):
    ponto_corte = random.randint(1, N_QUEENS - 1)
    filho = pai1[:ponto_corte] + pai2[ponto_corte:]
    return filho

# 5. MUTAÇÃO
# Altera aleatoriamente uma posição
def mutacao(individuo):
    if random.random() < TAXA_MUTACAO:
        gene_aleatorio = random.randint(0, N_QUEENS - 1)
        novo_valor = random.randint(0, N_QUEENS - 1)
        individuo[gene_aleatorio] = novo_valor
    return individuo

# --- FLUXO PRINCIPAL DO ALGORITMO GENÉTICO ---
def executar_ag():
    # Passo 1: População Inicial
    populacao = [criar_individuo() for _ in range(TAMANHO_POPULACAO)]
    melhor_solucao = None
    historico_fitness = []

    for geracao in range(GERACOES):
        # Avalia a população
        populacao = sorted(populacao, key=calcular_fitness)
        melhor_desta_geracao = populacao[0]
        score = calcular_fitness(melhor_desta_geracao)
        
        historico_fitness.append(score)

        # Se encontrou solução perfeita (0 ataques)
        if score == 0:
            melhor_solucao = melhor_desta_geracao
            print(f"Solução encontrada na geração {geracao}!")
            break
        
        # Cria nova geração
        nova_populacao = []
        
        # Elitismo: Mantém os 10% melhores para a próxima geração sem mudar
        elitismo_count = int(TAMANHO_POPULACAO * 0.1)
        nova_populacao.extend(populacao[:elitismo_count])

        # Preenche o resto com filhos
        while len(nova_populacao) < TAMANHO_POPULACAO:
            pai1 = selecao(populacao)
            pai2 = selecao(populacao)
            filho = crossover(pai1, pai2)
            filho = mutacao(filho)
            nova_populacao.append(filho)
        
        populacao = nova_populacao
        
        if geracao % 100 == 0:
            print(f"Geração {geracao} | Melhor Score (Ataques): {score}")

    return melhor_solucao, historico_fitness

# --- VISUALIZAÇÃO ---
def plotar_resultado(solucao, historico):
    if not solucao:
        print("Não foi encontrada solução perfeita no limite de gerações.")
        return

    # Gráfico da Evolução
    plt.figure(figsize=(10, 4))
    plt.plot(historico)
    plt.title("Evolução do Fitness (Menos ataques é melhor)")
    plt.xlabel("Geração")
    plt.ylabel("Número de Conflitos")
    plt.grid(True)
    plt.show()

    # Gráfico do Tabuleiro
    tabuleiro = np.zeros((N_QUEENS, N_QUEENS))
    # Pinta o xadrez
    tabuleiro[1::2, ::2] = 1
    tabuleiro[::2, 1::2] = 1
    
    fig, ax = plt.subplots(figsize=(6,6))
    ax.imshow(tabuleiro, cmap='gray', interpolation='nearest')
    
    # Coloca as Rainhas
    # solucao[coluna] = linha
    for col, linha in enumerate(solucao):
        ax.text(col, linha, '♕', fontsize=30, ha='center', va='center', color='red')
        
    ax.set_title(f"Solução Final (AG) - N={N_QUEENS}")
    plt.show()

# Executa
if __name__ == "__main__":
    melhor_ind, hist = executar_ag()
    plotar_resultado(melhor_ind, hist)