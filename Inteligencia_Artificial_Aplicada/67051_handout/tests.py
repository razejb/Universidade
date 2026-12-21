# tests.py
# Teste que foi feito no papel

from inference import calc_posterior


def print_posterior(posterior, title):
    print("\n" + title)

    for i in range(len(posterior)):
        for j in range(len(posterior[0])):
            print(f"({i},{j}):{posterior[i][j]:.4f}  ", end="")
        print()


def show_some_positions(posterior, expected, title):
    print("\n" + title)
  
    for pos in expected:
        i = pos[0]
        j = pos[1]
        print(f"{pos}  papel={expected[pos]:.4f}  codigo={posterior[i][j]:.4f}")


def test_a():

    print("TESTE A: GPR em (0,0) = MODERATE")

    evidences = {("GPR", 0, 0): "MODERATE"}
    posterior = calc_posterior(3, 3, evidences)

    print_posterior(posterior, "Posterior (3x3):")

    # valores do papel (exemplos)
    expected = {
        (0, 1): 0.3125,
        (1, 0): 0.3125,
        (0, 0): 0.0670,
        (2, 2): 0.0357,
    }

    show_some_positions(posterior, expected, "Comparacao com os valores do papel:")


def test_b():

    print("TESTE B: GPR em (0,0)=MODERATE + MAG em (1,0)=HIGH")

    evidences = {
        ("GPR", 0, 0): "MODERATE",
        ("MAG", 1, 0): "HIGH",
    }
    posterior = calc_posterior(3, 3, evidences)

    print_posterior(posterior, "Posterior (3x3):")

    # encontrar a celula com maior probabilidade
    best_i = 0
    best_j = 0
    best_p = posterior[0][0]

    for i in range(3):
        for j in range(3):
            if posterior[i][j] > best_p:
                best_p = posterior[i][j]
                best_i = i
                best_j = j

    print("\nCelula mais provavel:")
    print("posicao =", (best_i, best_j), "prob =", round(best_p, 4))


if __name__ == "__main__":
    test_a()
    test_b()

