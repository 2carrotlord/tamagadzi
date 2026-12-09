import pygame
import numpy as np

class PexesoBot():
    def __init__(self, xFSize, yFSize):
        self.memory = np.zeros((xFSize, yFSize), int)
        self.xFSize = xFSize
        self.yFSize = yFSize
        self.playNewWrong = 1
        self.playKnownRight = 0
    def newCard(self, card, xF, yF):
        self.memory[xF,yF] = card
    def collect(self, xF, yF):
        self.memory[xF,yF] = -1
        self.cards -= 1
    def playOne(self) -> tuple:
        pass
    def playTwo(self, x, y) -> tuple:
        pass
