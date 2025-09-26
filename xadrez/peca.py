import pygame

class Peca():

    def __init__(self,linha,coluna,cor):
        self.linha = linha
        self.coluna = coluna
        self.cor = cor
    

    def desenhar(self,tela,tamanho):
        x = self.coluna*tamanho + tamanho//2
        y = self.linha*tamanho + tamanho //2
        r = tamanho //3
        cor = None
        if self.cor == 'branco':
            cor = (121,180,134)
        else:
            cor = (248,180,134)
        pygame.draw.circle(tela,cor,(x,y),r)