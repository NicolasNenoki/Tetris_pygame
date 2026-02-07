import pygame as pg
import random
import time
#Lembrar de fazer um video
class Tetris:

    def __init__ (self, tamanho_janela):

        #Tamnho da janela do jogo
        pg.janela = pg.display.set_mode((tamanho_janela*14, tamanho_janela*20))

        #Fonte das letras no jogo
        pg.font.init()
        self.fonte = pg.font.SysFont("Corier New", tamanho_janela, bold = True)

        #FPS do game
        self.relogio = pg.time.Clock()
        self.tempo = 0

        #Cores
        self.preto = (0, 0, 0)
        self.branco = (255, 255, 255)
        self.cinza = (150, 150, 150)
        self.roxo = (171, 57, 219)
        self.azul = (23, 31, 223)
        self.azul_claro = (3, 133, 166)
        self.vermelho = (246, 51, 73)
        self.laranja = (250, 123, 21)
        self.amarelo = (245, 198, 42)
        self.verde = (99, 209, 21)

        #Variaveis do mouse
        self.status_ultimo_click(False, False, False)

        #Variaveis do jogo
        self.comeco_primeiro_jogo = True
        self.botao_restarte_aparecendo = True
        self.quadrado = tamanho_janela
        self.proximas_formas_listadas = ['', '', '', '']
        self.pontuacao = 0
        self.velocidade = 1
        self.selected_form = 'shape_1'
        self.posicao_shape = [4, 0]
        self.matrix_shape = [[]]
        self.new_shape = True

        #Formas do jogo
        self.shape = {
            'shape_1': {
                'shape': [[1, 1],
                          [1, 1]],
                'color': self.amarelo
            },
            'shape_2': {
                'shape': [[0, 1, 0],
                          [1, 1, 1]],
                'color': self.roxo
            },
            'shape_3': {
                'shape': [[1, 1, 1, 1]],
                'color': self.azul_claro
            },
            'shape_4': {
                'shape': [[1, 1, 0],
                          [0, 1, 1]],
                'color': self.vermelho
            },
            'shape_5': {
                'shape': [[0, 1, 1],
                          [1, 1, 0]],
                'color': self.verde
            },
            'shape_6': {
                'shape': [[1, 0, 0],
                          [1, 1, 1]],
                'color': self.azul
            },
            'shape_7': {
                'shape': [[0, 0, 1],
                          [1, 1, 1]],
                'color': self.laranja
            }
        }