import random

number_of_streaks = 0

for experiment_number in range(10000):

    # Generate 100 random coin flips
    coin_flips = []

    for i in range(100):
        if random.randint(0, 1) == 0:
            coin_flips.append('H')
        else:
            coin_flips.append('T')

    # Check for six consecutive identical results
    for i in range(len(coin_flips) - 5):

        if coin_flips[i:i + 6] == ['H'] * 6:
            number_of_streaks += 1
            break

        elif coin_flips[i:i + 6] == ['T'] * 6:
            number_of_streaks += 1
            break

# Calculate percentage
percentage = number_of_streaks / 10000 * 100

print("Number of experiments:", 10000)
print("Experiments containing a streak:", number_of_streaks)
print("Chance of streak: {:.2f}%".format(percentage))
