# Scheidt-Pelissen

Menu interativo em Python para gerenciar e analisar listas numéricas, desenvolvido para praticar lógica de programação, manipulação de listas e tratamento de exceções durante os estudos de Análise e Desenvolvimento de Sistemas (CEUNSP).

## Funcionalidades

O programa funciona através de um menu interativo no terminal com as seguintes opções:

1. **Limpar a lista:** Remove todos os elementos atuais mediante confirmação.
2. **Incluir novo item:** Adiciona números inteiros à lista com validação de entrada (`try/except`).
3. **Exibir o conteúdo da lista:** Mostra o estado atual dos elementos armazenados.
4. **Analisar a lista:** Submenu completo que calcula:
   * Quantidade total de itens;
   * Contagem de números pares e ímpares;
   * Contagem de números positivos, negativos e neutros;
   * Maior e menor valor da lista;
   * Média aritmética dos valores.
5. **Remover item da lista:** Busca e remove um número específico da lista com confirmação do usuário.
6. **Sair do programa:** Encerra a execução (`break`).
   
## Conceitos aplicados
* Criação de funções (`def`)
* Estruturas de repetição (`while` e `for`) e condicionais (`if/elif/else`)
* Tratamento de erros de digitação (`ValueError`)
* Manipulação de listas em Python (`append`, `remove`, `clear`, `len`, `max`, `min`, `sum`)
