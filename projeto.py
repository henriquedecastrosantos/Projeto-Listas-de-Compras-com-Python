Lista = []

item_modelo = {
    'descricao':'ssadfasd',
    'quantidade': 12,
    'comprado': False
}


def main():
    while True:
        print("\nMenu:")
        print("1. Adicionar item")
        print("2. Listar itens")
        print("3. Marcar item como comprado")
        print("4. Remover item")
        print("5. Sair")
        print("6. Editar quantidade")
        print("7. Mostrar itens não comprados")
        opc = input("Escolha: ")
        
        if opc=="1":
            item = input("Qual item gostaria de adicionar?: ")
            quantidade = input("Qual a quantidade?: ")
            adicionar_item(descricao=item,quantidade=quantidade)

        elif opc=="2":
            listar_itens()
        elif opc=="3":
            indice = int(input("Digite o indice do item que deseja marcar: "))
            marcar_comprado(indice)
        elif opc=="4":
            indice = int(input("Digite o indice do item que deseja remover: "))
            remover_item(indice)
        elif opc=="5":
            print("Finalizando programa.")
            break
        elif opc=="6":
            indice = indice = int(input("Digite o indice do item que deseja editar a quantidade: "))
            quantidade_nova = int(input("Digite a nova quantidade do item: "))
            editar_quantidade(indice, quantidade_nova)
        elif opc=="7":
            mostrar_nao_comprados()

def adicionar_item(descricao, quantidade):
    Lista.append({'descricao':descricao, 'quantidade':quantidade,'comprado':False})

def listar_itens():
    if not Lista:
        print("Não há itens na lista de compras.")
    else:
        for i, itens in enumerate(Lista):
            status = '[X]' if Lista[i]['comprado'] == True else '[ ]'
            print(f'{i+1} . {status} {Lista[i]['quantidade']}x {Lista[i]['descricao']}')


def marcar_comprado(indice):
    if 0 <= indice <= len(Lista):
        Lista[indice]['comprado'] = True
        print(f'O item {Lista[indice]['descricao']} foi marcado como comprado.')
    else:
        print('Indice de item inválido.')

def remover_item(indice):
    if 0 <= indice <= len(Lista):
        del Lista[indice]
    else:
        print("Indice de item inválido.")

def editar_quantidade(indice, quantidade_nova):
    if 0 <= indice <= len(Lista):
        Lista[indice]['quantidade'] = quantidade_nova
    else:
        print("Indice de item inválido.")

def mostrar_nao_comprados():
    if not Lista:
        print("Não há itens na lista de compras.")
    else:
        for i, itens in enumerate(Lista):
            status = '[X]' if Lista[i]['comprado'] == True else '[ ]'
            if Lista[i]['comprado'] == False:
                print(f'{i+1} . {status} {Lista[i]['quantidade']}x {Lista[i]['descricao']}')

main()