# inference.py
# Para cada célula (ai,aj) (hipótese do artefacto), calcular:
# prior * produto das verosimilhanças das evidências
# e no fim normalizar para somar 1.

from sensors import likelihood_sensor
from utils import manhattan_distance


def calc_posterior(m, n, evidences):
    # criar matriz de pesos (não normalizados)
    weights = []
    for ai in range(m):
        row = []
        for aj in range(n):
            row.append(0.0)
        weights.append(row)

    # prior uniforme
    prior = 1.0 / (m * n)

    # calcular peso para cada hipótese (ai, aj)
    for ai in range(m):
        for aj in range(n):
            w = prior

            # multiplicar pelas evidências (sensor, i, j -> reading)
            for key in evidences:
                sensor = key[0]
                i = key[1]
                j = key[2]
                reading = evidences[key]

                d = manhattan_distance(i, j, ai, aj)
                w = w * likelihood_sensor(sensor, reading, d)

            weights[ai][aj] = w

    # somar todos os pesos para normalizar
    total = 0.0
    for ai in range(m):
        for aj in range(n):
            total = total + weights[ai][aj]

    # se der 0 , volta ao uniforme
    if total == 0.0:
        posterior = []
        for i in range(m):
            row = []
            for j in range(n):
                row.append(prior)
            posterior.append(row)
        return posterior

    #criar posterior normalizado
    posterior = []
    for ai in range(m):
        row = []
        for aj in range(n):
            row.append(weights[ai][aj] / total)
        posterior.append(row)

    return posterior
