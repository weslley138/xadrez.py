# pip install pygame
import pygame
from xadrez.peca import Peca
from xadrez.torre_cavalo import Torre, Cavalo

class Tabuleiro():

    def __init__(self, tela):
        self.tela = tela
        self.linhas = 8
        self.colunas = 8
        self.tamanho = 70
        self.pecas = []
        self.inicializar_pecas()
    
    def inicializar_pecas(self):
        # Torres
        self.pecas.append(Torre(0,0,"branco"))
        self.pecas.append(Torre(0,7,"branco"))
        self.pecas.append(Torre(7,0,"preta"))
        self.pecas.append(Torre(7,7,"preta"))
        # Cavalos
        self.pecas.append(Cavalo(0,1,"branco"))
        self.pecas.append(Cavalo(0,6,"branco"))
        self.pecas.append(Cavalo(7,1,"preta"))
        self.pecas.append(Cavalo(7,6,"preta"))
        # Bispos
        from xadrez.torre_cavalo import Bispo, Rainha, Rei
        self.pecas.append(Bispo(0,2,"branco"))
        self.pecas.append(Bispo(0,5,"branco"))
        self.pecas.append(Bispo(7,2,"preta"))
        self.pecas.append(Bispo(7,5,"preta"))
        # Rainha
        self.pecas.append(Rainha(0,3,"branco"))
        self.pecas.append(Rainha(7,3,"preta"))
        # Rei
        self.pecas.append(Rei(0,4,"branco"))
        self.pecas.append(Rei(7,4,"preta"))
        # Peões (Peca)
        for c in range(self.colunas):
            self.pecas.append(Peca(1, c, "branco"))
            self.pecas.append(Peca(6, c, "preta"))
        
    
    def desenhar(self):
        for linha in range(self.linhas):
            for coluna in range(self.colunas):
                cor = None
                if (linha +coluna)%2==0:
                    cor=(0,0,0)
                else:
                    cor=(255,255,255)
                x = coluna*self.tamanho
                y = linha*self.tamanho
                pygame.draw.rect(self.tela,cor,(x,y,self.tamanho,self.tamanho))
        for peca in self.pecas:
            peca.desenhar(self.tela,self.tamanho)