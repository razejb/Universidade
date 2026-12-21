# game_state.py
# Estado do jogo

import random

from utils import manhattan_distance
from sensors import sample_reading
from inference import calc_posterior

SENSOR_COST = {"GPR": 5, "MAG": 3, "VIS": 1}


class GameState:
    def __init__(self, m, n, seed=None):
        if seed is not None:
            random.seed(seed)

        self.m = m
        self.n = n

        self.budget = 100
        self.game_over = False

        # posição do artefacto (i, j)
        self.artifact = (random.randrange(m), random.randrange(n))

        # evidências para a inferência:
        # chave: (sensor, i, j) -> valor: reading
        self.evidences = {}

        # histórico:
        self.history = []

        # posterior inicial uniforme
        self.posterior = []
        for i in range(m):
            row = []
            for j in range(n):
                row.append(1 / (m * n))
            self.posterior.append(row)

        self.last_action = None

    def survey(self, sensor, i, j):
        if self.game_over:
            raise RuntimeError("Jogo terminado. Não podes fazer survey.")

        if sensor not in SENSOR_COST:
            raise ValueError("Sensor inválido.")

        if i < 0 or i >= self.m or j < 0 or j >= self.n:
            raise ValueError("Célula fora da grelha.")

        cost = SENSOR_COST[sensor]
        if self.budget < cost:
            raise RuntimeError("Budget insuficiente para este sensor.")

        # descontar budget
        self.budget = self.budget - cost

        # calcular distância real ao artefacto
        ar = self.artifact[0]
        ac = self.artifact[1]
        d_real = manhattan_distance(i, j, ar, ac)

        # gerar leitura do sensor
        reading = sample_reading(sensor, d_real)

        # guardar evidência (se repetir, substitui automaticamente)
        self.evidences[(sensor, i, j)] = reading

        # recalcular posterior
        self.posterior = calc_posterior(self.m, self.n, self.evidences)

        # guardar ação (para UI)
        self.last_action = ("SURVEY", sensor, i, j, reading)

        # guardar histórico (para UI)
        msg = "SURVEY " + sensor + " (" + str(i) + "," + str(j) + ") = " + str(reading)
        msg = msg + " | cost=" + str(cost) + " | budget=" + str(self.budget)
        self.history.append(msg)

        return reading

    def excavate(self, i, j):
        if self.game_over:
            raise RuntimeError("Já escavaste. Jogo terminado.")

        if i < 0 or i >= self.m or j < 0 or j >= self.n:
            raise ValueError("Célula fora da grelha.")

        self.game_over = True

        if (i, j) == self.artifact:
            score = self.budget
        else:
            score = 0

        self.last_action = ("EXCAVATE", i, j, score)

        msg = "EXCAVATE (" + str(i) + "," + str(j) + ") score=" + str(score)
        msg = msg + " | artifact=(" + str(self.artifact[0]) + "," + str(self.artifact[1]) + ")"
        self.history.append(msg)

        return score

    def best_cell(self):
        best_i = 0
        best_j = 0
        best_p = -1.0

        for i in range(self.m):
            for j in range(self.n):
                p = self.posterior[i][j]
                if p > best_p:
                    best_p = p
                    best_i = i
                    best_j = j

        return best_i, best_j, best_p

