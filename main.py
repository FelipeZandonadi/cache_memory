import Algoritmos_Substituicao
import random

# Inicializando Memória Principal
MEMORIA_PRINCIPAL = [{'endereco': i, 'valor': [random.randint(-1000, 1000) for _ in range(4)]} for i in range(256)]

# Inicializando Memória Cache
TAMANHO_CACHE = 4
cache = [{'tag': None, 'dados': None, 'dirty': False, 'tempo': 0, 'freq': 0, 'ord': 0} for _ in range(TAMANHO_CACHE)]

politicas = Algoritmos_Substituicao.algoritmo_substituicao(cache, MEMORIA_PRINCIPAL)

def main():
    ALGO_SUBSTIUICAO = Algoritmos_Substituicao.AlgoritmoSubstituicao.FIFO
    opcao = ''
    while opcao != 's':
        print(f'[1] Escolher Algoritmo de Substituição (default: {ALGO_SUBSTIUICAO.name})')
        print('[2] Buscar Bloco')
        print('[3] Atualizar Bloco')
        print('[4] Imprimir Cache')
        print('[5] Imprimir Memória Principal')
        print('[s] Sair')
        opcao = input('Escolha uma opção: ')
        if opcao == '1':
            print('[1] FIFO')
            print('[2] LRU')
            print('[3] LFU')
            algoritmo = input('Escolha um algoritmo de substituição: ')
            if algoritmo == '1':
                ALGO_SUBSTIUICAO = Algoritmos_Substituicao.AlgoritmoSubstituicao.FIFO
            elif algoritmo == '2':
                ALGO_SUBSTIUICAO = Algoritmos_Substituicao.AlgoritmoSubstituicao.LRU
            elif algoritmo == '3':
                ALGO_SUBSTIUICAO = Algoritmos_Substituicao.AlgoritmoSubstituicao.LFU
            else:
                print('Opção inválida')
        elif opcao == '2':
            posicao = int(input('Digite a tag: '))
            print(f'\n{politicas.get_block(posicao, ALGO_SUBSTIUICAO)}\n')
        elif opcao == '3':
            posicao = int(input('Digite a tag: '))
            valor = int(input('Digite o novo valor: '))
            politicas.update_block(posicao, valor, ALGO_SUBSTIUICAO)
        elif opcao == '4':
            print('\n')
            politicas.imprimir_cache()
            print('\n')
        elif opcao == '5':
            print('\n')
            politicas.imprimir_memoria_principal()
            print('\n')
        elif opcao == 's':
            print('Encerrando...')
        else:
            print('Opção inválida')


if __name__ == '__main__':
    main()