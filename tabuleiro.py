import pygame
import sys

# Inicializar Pygame
pygame.init()

# Configurações
LARGURA, ALTURA = 640, 640
TAMANHO_CASA = LARGURA // 8
FPS = 60

# Cores
BRANCO = (255, 255, 255)
PRETO = (0, 0, 0)
MARROM_CLARO = (210, 180, 140)
MARROM_ESCURO = (139, 69, 19)
VERDE_SELECAO = (0, 255, 0, 100)
VERMELHO = (255, 0, 0)

# Configurar tela
tela = pygame.display.set_mode((LARGURA, ALTURA))
pygame.display.set_caption("Xadrez - Regras do Peão")
relogio = pygame.time.Clock()

class Peca:
    def __init__(self, cor, tipo):
        self.cor = cor  # 'branco' ou 'preto'
        self.tipo = tipo  # 'peao'
        self.ja_moveu = False
        self.pode_mover_duas = True  # Pode mover 2 casas no primeiro movimento

    def desenhar(self, x, y):
        cor_peca = BRANCO if self.cor == 'branco' else PRETO
        centro_x = x * TAMANHO_CASA + TAMANHO_CASA // 2
        centro_y = y * TAMANHO_CASA + TAMANHO_CASA // 2
        raio = TAMANHO_CASA // 3
        
        pygame.draw.circle(tela, cor_peca, (centro_x, centro_y), raio)
        
        # Peão branco com contorno preto, preto com contorno branco
        contorno = PRETO if self.cor == 'branco' else BRANCO
        pygame.draw.circle(tela, contorno, (centro_x, centro_y), raio, 2)

class Tabuleiro:
    def __init__(self):
        self.casas = [[None for _ in range(8)] for _ in range(8)]
        self.peca_selecionada = None
        self.movimentos_validos = []
        self.inicializar_pecas()
    
    def inicializar_pecas(self):
        # Peões brancos (linha 6 - que será a linha 2 no tabuleiro visual)
        for x in range(8):
            self.casas[6][x] = Peca('branco', 'peao')
        
        # Peões pretos (linha 1 - que será a linha 7 no tabuleiro visual)
        for x in range(8):
            self.casas[1][x] = Peca('preto', 'peao')
    
    def obter_peca(self, x, y):
        return self.casas[y][x]
    
    def mover_peca(self, x_inicio, y_inicio, x_fim, y_fim):
        peca = self.casas[y_inicio][x_inicio]
        self.casas[y_inicio][x_inicio] = None
        self.casas[y_fim][x_fim] = peca
        
        # Marcar que o peão já moveu
        peca.ja_moveu = True
        
        # Verificar promoção
        self.verificar_promocao(x_fim, y_fim, peca)
    
    def verificar_promocao(self, x, y, peca):
        # Promoção: branco na linha 0 (última linha), preto na linha 7 (última linha)
        if peca.tipo == 'peao':
            if (peca.cor == 'branco' and y == 0) or (peca.cor == 'preto' and y == 7):
                print(f"Peão {peca.cor} promovido! Substituindo por Rainha.")
                # Na implementação completa, aqui teria uma interface para escolher a peça
                # Por enquanto, sempre promove para rainha
    
    def obter_movimentos_validos_peao(self, x, y, peca):
        movimentos = []
        direcao = -1 if peca.cor == 'branco' else 1  # Branco move para cima (y-1), preto para baixo (y+1)
        
        # Movimento para frente (1 casa)
        novo_y = y + direcao
        if 0 <= novo_y < 8 and self.casas[novo_y][x] is None:
            movimentos.append((x, novo_y))
            
            # Movimento duplo (2 casas) - primeiro movimento
            if not peca.ja_moveu and peca.pode_mover_duas:
                novo_y2 = y + (2 * direcao)
                if 0 <= novo_y2 < 8 and self.casas[novo_y2][x] is None:
                    movimentos.append((x, novo_y2))
        
        # Capturas diagonais
        for dx in [-1, 1]:
            novo_x = x + dx
            novo_y = y + direcao
            if 0 <= novo_x < 8 and 0 <= novo_y < 8:
                peca_alvo = self.casas[novo_y][novo_x]
                if peca_alvo is not None and peca_alvo.cor != peca.cor:
                    movimentos.append((novo_x, novo_y))
        
        return movimentos
    
    def selecionar_peca(self, x, y):
        peca = self.obter_peca(x, y)
        if peca:
            self.peca_selecionada = (x, y)
            if peca.tipo == 'peao':
                self.movimentos_validos = self.obter_movimentos_validos_peao(x, y, peca)
            else:
                self.movimentos_validos = []
            return True
        return False
    
    def mover_para(self, x, y):
        if self.peca_selecionada and (x, y) in self.movimentos_validos:
            x_inicio, y_inicio = self.peca_selecionada
            self.mover_peca(x_inicio, y_inicio, x, y)
            self.peca_selecionada = None
            self.movimentos_validos = []
            return True
        return False
    
    def desenhar(self):
        # Desenhar tabuleiro
        for y in range(8):
            for x in range(8):
                cor = MARROM_CLARO if (x + y) % 2 == 0 else MARROM_ESCURO
                pygame.draw.rect(tela, cor, (x * TAMANHO_CASA, y * TAMANHO_CASA, TAMANHO_CASA, TAMANHO_CASA))
        
        # Destacar movimentos válidos
        for x, y in self.movimentos_validos:
            superficie = pygame.Surface((TAMANHO_CASA, TAMANHO_CASA), pygame.SRCALPHA)
            pygame.draw.rect(superficie, VERDE_SELECAO, (0, 0, TAMANHO_CASA, TAMANHO_CASA))
            tela.blit(superficie, (x * TAMANHO_CASA, y * TAMANHO_CASA))
        
        # Destacar peça selecionada
        if self.peca_selecionada:
            x, y = self.peca_selecionada
            pygame.draw.rect(tela, VERMELHO, (x * TAMANHO_CASA, y * TAMANHO_CASA, TAMANHO_CASA, TAMANHO_CASA), 3)
        
        # Desenhar peças
        for y in range(8):
            for x in range(8):
                peca = self.casas[y][x]
                if peca:
                    peca.desenhar(x, y)

def main():
    tabuleiro = Tabuleiro()
    
    while True:
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            
            elif evento.type == pygame.MOUSEBUTTONDOWN:
                x, y = pygame.mouse.get_pos()
                casa_x, casa_y = x // TAMANHO_CASA, y // TAMANHO_CASA
                
                if not tabuleiro.peca_selecionada:
                    # Selecionar peça
                    tabuleiro.selecionar_peca(casa_x, casa_y)
                else:
                    # Mover peça ou selecionar outra
                    if not tabuleiro.mover_para(casa_x, casa_y):
                        # Se não moveu, tenta selecionar outra peça
                        tabuleiro.selecionar_peca(casa_x, casa_y)
        
        # Desenhar
        tela.fill(PRETO)
        tabuleiro.desenhar()
        pygame.display.flip()
        relogio.tick(FPS)

if __name__ == "__main__":
    main()