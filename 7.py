import random
import matplotlib.pyplot as plt


def simulate_dice_rolls(num_rolls):
    counts = {s: 0 for s in range(2, 13)}

    for _ in range(num_rolls):
        dice1 = random.randint(1, 6)
        dice2 = random.randint(1, 6)
        total = dice1 + dice2
        counts[total] += 1

    probabilities = {s: counts[s] / num_rolls for s in counts}

    return probabilities


def plot_probabilities(probabilities, accuracy):
    sums = list(probabilities.keys())
    probs = list(probabilities.values())

    # Створення графіка
    plt.bar(sums, probs, tick_label=sums, color="#1296F0", alpha=0.7)
    plt.xlabel('Сума чисел на кубиках')
    plt.ylabel('Ймовірність')
    plt.title(f'Ймовірність суми чисел на двох кубиках (Монте-Карло, {accuracy} кидків)')

    # Додавання відсотків випадання на графік
    for i, prob in enumerate(probs):
        plt.text(sums[i], prob, f"{prob*100:.2f}%", ha='center', va='bottom')

    plt.ylim(0, 0.18)
    plt.show()


if __name__ == "__main__":
    # Теоретичні ймовірності
    theoretical = {
        2: 1/36, 3: 2/36, 4: 3/36, 5: 4/36, 6: 5/36,
        7: 6/36, 8: 5/36, 9: 4/36, 10: 3/36, 11: 2/36, 12: 1/36
    }

    for accuracy in [100, 1000, 10000, 100000]:
        # Симуляція кидків і обчислення ймовірностей
        probabilities = simulate_dice_rolls(accuracy)

        print(f"\n=== {accuracy} кидків ===")
        print("Сума | Симуляція (%) | Теорія (%)")
        for s in range(2, 13):
            print(f"{s:>4} | {probabilities[s]*100:10.2f}% | {theoretical[s]*100:9.2f}%")

        # Відображення ймовірностей на графіку
        plot_probabilities(probabilities, accuracy)
