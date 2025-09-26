import pygame
from xadrez.peca import Peca

class Torre(Peca):
    def desenhar(self, tela, tamanho):
        x = self.coluna * tamanho + tamanho // 2
        y = self.linha * tamanho + tamanho // 2
        r = tamanho // 3
        cor = (121,180,134) if self.cor == 'branco' else (248,180,134)
        pygame.draw.rect(tela, cor, (x - r//2, y - r//2, r, r))

class Cavalo(Peca):
    def desenhar(self, tela, tamanho):
        x = self.coluna * tamanho + tamanho // 2
        y = self.linha * tamanho + tamanho // 2
        r = tamanho // 3
        cor = (121,180,134) if self.cor == 'branco' else (248,180,134)
        pontos = [
            (x, y - r//2),
            (x - r//2, y + r//2),
            (x + r//2, y + r//2)
        ]
        pygame.draw.polygon(tela, cor, pontos)

class Bispo(Peca):
    def desenhar(self, tela, tamanho):
        x = self.coluna * tamanho + tamanho // 2
        y = self.linha * tamanho + tamanho // 2
        r = tamanho // 3
        cor = (121,180,134) if self.cor == 'branco' else (248,180,134)
        pygame.draw.ellipse(tela, cor, (x - r//2, y - r//2, r, r))

class Rainha(Peca):
    def desenhar(self, tela, tamanho):
        x = self.coluna * tamanho + tamanho // 2
        y = self.linha * tamanho + tamanho // 2
        r = tamanho // 3
        cor = (121,180,134) if self.cor == 'branco' else (248,180,134)
        pygame.draw.circle(tela, cor, (x, y), r)
        pygame.draw.rect(tela, (0,0,0), (x - r//4, y - r//2, r//2, r//4))

class Rei(Peca):
    def desenhar(self, tela, tamanho):
        x = self.coluna * tamanho + tamanho // 2
        y = self.linha * tamanho + tamanho // 2
        r = tamanho // 3
        cor = (121,180,134) if self.cor == 'branco' else (248,180,134)
        pygame.draw.circle(tela, cor, (x, y), r)
        pygame.draw.line(tela, (0,0,0), (x, y - r//2), (x, y + r//2), 2)
        pygame.draw.line(tela, (0,0,0), (x - r//4, y), (x + r//4, y), 2)
