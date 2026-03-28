while True:
    print("\n1-Adicionar tarefa\n2-Listar tarefas\n3-Sair")
    opcao = input("Escolha: ")

    if opcao == "1":
        tarefa = input("Digite a tarefa: ")
        with open("tarefas.txt", "a") as f:
            f.write(tarefa + "\n")

    elif opcao == "2":
        try:
            with open("tarefas.txt", "r") as f:
                tarefas = f.readlines()
                for i, t in enumerate(tarefas, 1):
                    print(f"{i}. {t.strip()}")
        except FileNotFoundError:
            print("Nenhuma tarefa encontrada.")

    elif opcao == "3":
        break