# Problema das N-Rainhas — Solução com Algoritmo Genético 🧬

Este projeto implementa a resolução do **Problema das N-Rainhas** utilizando **Algoritmo Genético (AG)** implementado em **Python**. O objetivo é posicionar N rainhas em um tabuleiro de dimensão N×N de forma que nenhuma delas se ataque — ou seja, nenhuma rainha pode estar na mesma linha, coluna ou diagonal que outra.

---

## Sobre o Projeto

Diferente da força bruta ou backtracking, este código não testa todas as combinações sequencialmente. Ele **evolui** uma população de tabuleiros aleatórios ao longo de várias gerações até encontrar uma **solução otimizada**.

**Destaques:**
Visualização Gráfica: Gera gráficos da evolução do aprendizado e desenha o tabuleiro final.
Bibliotecas: Utiliza numpy para cálculos e matplotlib para visualização.
Heurística: Demonstração prática de cruzamento (crossover), mutação e seleção natural.

---

## Como Funciona

O código segue o ciclo evolutivo padrão:

1. **Representação (Cromossoma):** Cada tabuleiro é uma lista de números, onde o índice é a coluna e o valor é a linha da rainha.
2. **População Inicial:** Gera 100 tabuleiros com posições totalmente aleatórias.
3. **Fitness (Avaliação):** Calcula o número de conflitos (ataques) entre rainhas. Quanto menor o número de ataques, melhor o indivíduo.
4. **Seleção:** Os melhores tabuleiros têm maior probabilidade de serem escolhidos como "pais".
5. **Crossover (Cruzamento):** Combina partes de dois tabuleiros pais para criar um filho, misturando suas características.
6. **Mutação:** Altera aleatoriamente a posição de uma rainha num tabuleiro para manter a diversidade genética e evitar soluções presas em mínimos locais.
7. **Elitismo:** Os melhores indivíduos da geração atual são copiados diretamente para a próxima.

---

## Execução

Para executar este projeto, é necessário ter o Python 3 instalado e as bibliotecas gráficas e matemáticas.
Instale as dependências: Abra o terminal e execute:
```markdown
pip install numpy matplotlib
```

Execute o código:
```markdown
python nome_do_arquivo.py
```

Exemplo de Saída no Terminal:

```markdown
  Geração 0   | Melhor Score (Ataques): 6
  Geração 100 | Melhor Score (Ataques): 2
  ...
  Solução encontrada na geração 345!
```
---

## Resultados Visuais

| Evolução do Fitness (Aprendizado) | Solução Final (Tabuleiro) |
|:--------------------------------:|:-------------------------:|
| <img src="./img/grafico_final_8.png" width="400"> | <img src="./img/tabuleiro_final_8.png" width="400"> |
| *O gráfico mostra a redução de conflitos.* | *Posição final das 8 Rainhas.* |
