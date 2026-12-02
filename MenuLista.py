lista = [-2,-1,0,1,2]

def limpar_lista(lista):
  op_limpa = input("Você tem certeza que deseja limpar a lista? (sim/não)")
  if op_limpa == 'sim':
    lista.clear()
    print("\nSua lista foi limpa:",lista)
    return 
  elif op_limpa == 'não':
    print("Limpeza cancelada, Voltando ao menu...")
    return
  else:
    print("!! Digite apenas sim ou não !!")
    return

def incluir_lista(lista):
  while True:
        try:     
            entrada = int(input("Digite um numero inteiro para incluir na lista: ").strip())
            lista.append(entrada)
            print(f"o numero '{entrada}' foi adicionado a lista: {lista}" )

            while True:
              continuar = input("Deseja adicionar outro numero? (sim/não): ").strip().lower()
              
              if continuar == 'sim':
                 break
              
              elif continuar == 'não':
                print("voltando ao menu...")
                return
              
              else:
                 print("!!! Digite apenas sim ou não !!!")

        except ValueError:
          print("Digite apenas numeros validos para adicionar!!")

def analisar_lista(lista):
    if len(lista)== 0:
      print("Sua lista esta vazia!!")
      print("Voltando para o menu...")
      return
    
    while True:
      print("""
      ===============ANALISE===============
              
        Escolha uma opção para continuar:
        1. Quantidade de intens na lista
        2. Quantidade de números pares e impares
        3. Quantidade de números positivos, negativos e neutros
        4. O maior e o menor numero da lista
        5. A media de valores da lista
        6. Voltar para o menu principal
            
      =====================================
        """)
      op = input("Escolha uma opção para analisar: ").lower().strip()
      
      if op == "1":
         print()
         print("Essa é a quantidade de itens da sua lista:",len(lista))

      elif op == "2":
        print()
        pares = 0
        impares = 0
        for n in lista:
            if n % 2 == 0:
               pares += 1
            elif n %2 != 0:
               impares += 1
        print("Quantidade de numeros pares:",pares)
        print("Quantidade de numeros impares:",impares)

      elif op == "3":
        print()
        positivos = 0
        negativos = 0
        neutros = 0
        for n in lista:
            if n > 0:
               positivos += 1
            elif n < 0:
               negativos += 1
            else:
               neutros += 1
        print("Quantidade de numeros positivos:",positivos)
        print("Quantidade de numeros negativos:",negativos)
        print("Quantidade de numeros neutros:",neutros)
      
      elif op == "4":
         print()
         print(f"Esse é o maior numero da lista: {max(lista)}")
         print(f"E esse é o menor numero da lista: {min(lista)}")
      
      elif op == "5":
         print()
         print(f"Essa é a média de valores da lista: {sum(lista)/len(lista)}")
      
      elif op == "6":
         print("Voltando para o menu...")
         return

def remover_lista(lista):
   while True:
      try:
          num = int(input("Digite o numero que deseja remover da lista: "))
          if num in lista:
              numconfrm = input(f"Você tem certeza que deseja remover o numero {num} da lista? (sim/não): ").lower().strip()
              if numconfrm == 'sim':
                 lista.remove(num)
                 print(f'O numero "{num}" foi removido da lista: {lista}')

                 while True:
                    continuar = input("Deseja remover outro numero? (sim/não): ").lower().strip()
                    if continuar == "sim":
                       break
                    elif continuar == "não":
                       print("Retornando ao menu...")
                       return
                    else:
                       print("!!! Digite apenas sim ou não !!!!")

          elif not num in lista:
             print("O numero não existe na lista tente outro")

      except ValueError:
         print("!!! Digite apenas numeros inteiros !!!")

while True:
  print("""
      ===============menu===============
              
        Escolha uma opção para continuar:
        1. Limpar a lista
        2. Incluir novo item
        3. Exibir o conteúdo da lista
        4. Analisar a lista
        5. Remover item da lista
        6. Sair do programa
      ==================================
        """)
  op = input("Escolha uma opção: ")

  if op == '1':
    limpar_lista(lista)

  elif op == '2':
    incluir_lista(lista)

  elif op == '3':
    print(f"Esta é sua lista atual:{lista}")

  elif op == '4':
    analisar_lista(lista)
    

  elif op == '5':
    remover_lista(lista)

  elif op == '6':
    print("Finalizando o programa...")
    break
  
  else:
     print()
     print("=======================================")
     print("!!! Digite apenas uma opção valida !!!")
     print("=======================================")
