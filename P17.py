import random
words = ["office", "panda", "cabin", "ginger"]
pc_word = random.choice(words)
sharta = ["_"] * len(pc_word)
print(" ".join(sharta))
lives = 6
while "_" in sharta and lives > 0:
    ur_letter = input("guess a letter.. ")
    if ur_letter not in pc_word:
        lives -= 1
    for x in range(len(pc_word)):
        if pc_word[x] == ur_letter:
            sharta[x] = ur_letter
    print(" ".join(sharta))
    print(f"you have {lives} tries")
if lives == 0:
    print("LOST")
else:
    print("...win...")
