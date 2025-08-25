from enum import Enum
import random
import copy

class AlgoritmoSubstituicao(Enum):
    FIFO = 'fifo'
    LRU = 'lru'
    LFU = 'lfu'

class algoritmo_substituicao:

    def __init__(self, cache, memoria_principal):
        self.__indice = 1
        self.__nao_completa = 0
        self.cache = cache
        self.memoria_principal = memoria_principal

    def get_block(self, tag, algoritmo):
        """Substitui um bloco da cache utilizando o algoritmo de substituição."""
        tag = tag // 4

        for bloco in self.cache:
            bloco['tempo'] += 1

        for bloco in self.cache:
            if bloco['tag'] == tag:
                bloco['tempo'] = 0
                bloco['freq'] += 1
                return bloco['dados']

        if self.__nao_completa < 4:
            indice_livre = []
            for i, bloco in enumerate(self.cache):
                if bloco['tag'] is None:
                    indice_livre.append(i)
            posi = indice_livre[random.randint(0, len(indice_livre) - 1)]
            self.cache[posi].update({
                'tag': tag,
                'dados': copy.deepcopy(self.memoria_principal[tag]['valor']),
                'dirty': False,
                'tempo': 0,
                'freq': 1,
                'ord': self.__indice
            })
            self.__indice += 1
            self.__nao_completa += 1
            return self.cache[posi]['dados']
        else:
            if algoritmo == AlgoritmoSubstituicao.FIFO:
                bloco = self.substituir_fifo(tag, self.cache)
            elif algoritmo == AlgoritmoSubstituicao.LRU:
                bloco = self.substituir_lru(tag)
            elif algoritmo == AlgoritmoSubstituicao.LFU:
                bloco = self.substituir_lfu(tag)
            return bloco['dados']

    def atualiza_memoria(self, bloco_removido):
        endereco = bloco_removido['tag']
        self.memoria_principal[endereco]['valor'] = bloco_removido['dados']

    def substituir_fifo(self, tag):
        """Substitui o bloco mais antigo na cache (FIFO)."""
        bloco_mais_antigo = min(self.cache, key=lambda x: x['ord'])
        
        if bloco_mais_antigo['dirty']:
            self.atualiza_memoria(bloco_mais_antigo)

        novo_bloco = next((bloco for bloco in self.memoria_principal if bloco['endereco'] == tag), None)
        if novo_bloco:
            bloco_mais_antigo.update({
                'tag': tag,
                'dados': copy.deepcopy(novo_bloco['valor']),
                'dirty': False,
                'tempo': 0,
                'freq': 1,
                'ord': self.__indice
            })
            self.__indice += 1
        return bloco_mais_antigo

    def substituir_lru(self, tag):
        """Substitui o bloco menos recentemente usado na cache (LRU)."""
        bloco_menos_usado = min(self.cache, key=lambda x: x['tempo'])
        if bloco_menos_usado['dirty']:
            self.atualiza_memoria(bloco_menos_usado)
        
        novo_bloco = next((bloco for bloco in self.memoria_principal if bloco['endereco'] == tag), None)
        if novo_bloco:
            bloco_menos_usado.update({
                'tag': tag,
                'dados': copy.deepcopy(novo_bloco['valor']),
                'dirty': False,
                'tempo': 0,
                'freq': 1,
                'ord': self.__indice
            })
            self.__indice += 1
        return bloco_menos_usado

    def substituir_lfu(self, tag, cache):
        """Substitui o bloco menos frequentemente usado na cache (LFU)."""
        bloco_menos_usado = min(self.cache, key=lambda x: x['freq'])


        if bloco_menos_usado['dirty']:
            self.atualiza_memoria(bloco_menos_usado)
        
        novo_bloco = next((bloco for bloco in self.memoria_principal if bloco['endereco'] == tag), None)
        if novo_bloco:
            bloco_menos_usado.update({
                'tag': tag,
                'dados': copy.deepcopy(novo_bloco['valor']),
                'dirty': False,
                'tempo': 0,
                'freq': 1,
                'ord': self.__indice
            })
            self.__indice += 1
        return bloco_menos_usado

    def imprimir_cache(self):
        """Imprime a cache de forma bonita."""
        print("Cache:")
        print(f"{'Bloco':<6} {'Tag':<6} {'Dados':<20} {'Dirty':<6} {'Tempo':<6} {'Freq':<6} {'Ord':<6}")
        print("-" * 60)
        for i, bloco in enumerate(self.cache):
            tag = bloco['tag'] if bloco['tag'] is not None else 'None'
            dados = ', '.join(map(str, bloco['dados'])) if bloco['dados'] else 'None'
            dirty_value = 'True' if bloco['dirty'] else 'False'
            print(f"{i:<6} {tag:<6} {dados:<20} {dirty_value:<6} {bloco['tempo']:<6} {bloco['freq']:<6} {bloco['ord']:<6}")

    def imprimir_memoria_principal(self):
        """Imprime a memória principal de forma bonita."""
        print("Memória Principal:")
        print(f"{'Endereço':<8} {'Valor':<20}")
        print("-" * 30)
        for j, bloco in enumerate(self.memoria_principal):
            # valor = ', '.join(map(str, bloco['valor']))
            valor = str([f'[{i+4*j}] {posicao}' for i, posicao in enumerate(bloco['valor'])])
            print(f"{bloco['endereco']:<8} {valor}")

    def update_block(self, posicao, value, algoritmo):
        
        self.get_block(posicao, algoritmo)
        for bloco in self.cache:
            if bloco['tag'] == posicao//4:
                bloco['dados'][posicao%4] = value
                bloco['dirty'] = True
                return bloco['dados']


