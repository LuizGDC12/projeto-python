# armazenar os alunos
alunos = []
while True:
    print("Bem vindo ao programa de cadastro de alunos!"
        "\n1. Cadastrar aluno" \
        "\n2. Listar todos os alunos"
        "\n3. Buscar aluno pelo nome"
        "\n4. Remover aluno"
        "\n5. Mostrar média geral das notas"
        "\n6. Sair")

    opcao = int(input("Digite o que voce quer fazer: "))

    match opcao:
        # Sistema de cadastro de alunos e Salvar os dados na variável "alunos" como uma gaveta
        case 1: 
            nome = input("Digite o nome do aluno:")
            sobrenome = input("Digite o sobrenome do aluno:")
            data_nascimento = input("Digite a data de nascimento do aluno ex: 01/01/2000):")
            endereco_do_aluno = input("Digite o endereço do aluno:")
            celular_do_responsavel = int(input("Digite o celular do responsável:"))
            nota_1_bimestre = float(input("Digite a nota do primeiro bimestre do aluno:"))
            nota_2_bimestre = float(input("Digite a nota do segundo bimestre do aluno:"))
            nota_3_bimestre = float(input("Digite a nota do terceiro bimestre do aluno:"))
            nota_4_bimestre = float(input("Digite a nota do quarto bimestre do aluno:"))
            turma_do_aluno = int(input("Digite a turma do aluno:"))
            ficha_do_aluno = {
                "nome do aluno": nome,
                "sobrenome": sobrenome,
                "data_nascimento": data_nascimento,
                "endereco_do_aluno": endereco_do_aluno,
                "celular_do_responsavel": celular_do_responsavel,
                "nota_1_bimestre": nota_1_bimestre,
                "nota_2_bimestre": nota_2_bimestre,
                "nota_3_bimestre": nota_3_bimestre,
                "nota_4_bimestre": nota_4_bimestre,
                "turma_do_aluno": turma_do_aluno
            }
            print("Deseja salvar os dados cadastrados? (S/N)")
            resposta = input()
            if resposta.upper () == "S":
                alunos.append(ficha_do_aluno)
                print("Dados cadastrados com sucesso!")
            else:
                pass
            # listagem de todos os alunos cadastrados, turmas e notas totais
        case 2:
            if len(alunos) == 0:
                print("Nenhum aluno cadastrado.")
            else:
                for aluno in alunos:
                    print(f"Aluno: {aluno['nome do aluno']} {aluno['sobrenome']}",(f"\nTurma do aluno: {aluno['turma_do_aluno']}"))
                    print(f"Nota total: {sum([aluno['nota_1_bimestre'], aluno['nota_2_bimestre'], aluno['nota_3_bimestre'], aluno['nota_4_bimestre']])}")
                    print("-" * 45)

            # busca de aluno pelo nome, mostrando as informações do aluno encontrado
        case 3:
            nome_sobrenome_busca = input("Digite o nome do aluno: ").lower().strip()
            resultados_da_busca = []
            encontrado = False
            for aluno in alunos:
                nome_completo = (aluno["nome do aluno"] + " " + aluno["sobrenome"]).lower()
                if nome_sobrenome_busca in nome_completo:
                    resultados_da_busca.append(aluno)
                    encontrado = True
                if encontrado:
                    print(f"\nForam encontrados {len(resultados_da_busca)} alunos com esse nome '{nome_sobrenome_busca}':")
                    print("-" * 45)

                    for aluno in resultados_da_busca:
                        print(f"Aluno: {aluno['nome do aluno']} {aluno['sobrenome']} \tTurma: {aluno['turma_do_aluno']}")

                        nota_total = sum([aluno['nota_1_bimestre'], aluno['nota_2_bimestre'], aluno['nota_3_bimestre'], aluno['nota_4_bimestre']])
                        print(f"Nota total: {nota_total}")
                        print(f"Endereço: {aluno['endereco_do_aluno']}")
                        print(f"Celular do responsavel: {aluno['celular_do_responsavel']}")
                        print(f"Data de nascimento: {aluno['data_nascimento']}")
                        print("-" * 45)
                    else:
                        print(f"Nenhum aluno encontrado com o nome '{nome_sobrenome_busca}'")