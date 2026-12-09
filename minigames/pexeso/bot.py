import pygame
import numpy as np

class PexesoBot():
    def __init__(self, xFSize, yFSize):
        self.memory = np.zeros((xFSize, yFSize), int)
        self.xFSize = xFSize
        self.yFSize = yFSize
        self.probabilityRight = 0.85
        self.cards = 0
    def newCard(self, card, xF, yF):
        self.memory[xF,yF] = card
    def collect(self, xF, yF):
        self.memory[xF,yF] = -1
    def playOne(self) -> tuple:
        # playNewWrong (0) will select a card which has not yet been turned, or play incorrect pair
        # playKnownRight (1) will select a known card
        moveList = (self.memory > -1).nonzero()
        moveListB = list(zip(moveList[0], moveList[1]))
        return moveListB[np.random.random_integers(0, len(moveListB)-1)]
    def playTwo(self, x, y) -> tuple:
        choice = np.random.choice((0,1), p=(1-self.probabilityRight, self.probabilityRight))
        if choice:
            moveList = (self.memory == self.memory[x,y]).nonzero()
            if len(moveList[0]) == 2:
                if moveList[0][0] == x and moveList[1][0] == y:
                    return (moveList[0][1], moveList[1][1])
                else:
                    return (moveList[0][0], moveList[1][0])
        moveList = (self.memory > -1).nonzero()
        moveListB = list(zip(moveList[0], moveList[1]))
        moveI = np.random.random_integers(0, len(moveListB)-1)
        if moveListB[moveI] == (x,y):
            if moveI + 1 == len(moveListB): moveI -= 1
            else: moveI += 1
        return moveListB[moveI]

    def choice(self, turnOneChoice: int = None) -> int:
        nonZero = np.count_nonzero(self.memory)
        # Can we select new
        if nonZero == 0: self.probabilityRight = 1
        # Can we select known
        if self.cards == 0: self.probabilityRight = 0
        c = np.random.choice([0,1], p=[1-self.probabilityRight, self.probabilityRight])

