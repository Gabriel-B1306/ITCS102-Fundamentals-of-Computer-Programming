# CHARACTER LISTS (2 items each to match your template)
tanya = ["Magic Lieutenant Colonel", "Explosive Formula"]
visha = ["Loyal Adjutant", "Illusion Formula"]

luffy = ["Rubber Pirate Captain", "Gear Fifth"]
zoro = ["Cursed Swordsman", "Three Sword Style"]

sora = ["Genius Gamer", "Cold Reading"]
shiro = ["Genius Gamer", "Perfect Memory"]

asta = ["Anti-Magic Knight", "Demon Slayer Sword"]
yuno = ["Wind Magic Prodigy", "Spirit of Zephyr"]

# ANIME DICTIONARIES
saga_tanya = {
    "Tanya": tanya,
    "Visha": visha
}

one_piece = {
    "Luffy": luffy,
    "Zoro": zoro
}

no_game_no_life = {
    "Sora": sora,
    "Shiro": shiro
}

black_clover = {
    "Asta": asta,
    "Yuno": yuno
}

# CATEGORIES
isekai = {"Saga of Tanya the Evil": saga_tanya}
shonen = {"One Piece": one_piece, "Black Clover": black_clover}
strategy = {"No Game No Life": no_game_no_life}

# MAIN DICTIONARY
anime = {
    "Isekai": isekai,
    "Shonen": shonen,
    "Strategy": strategy
}

# ==========================================
# TRAVERSAL & OPERATIONS (Same structure as your example)
# ==========================================

print("=== 1. Going down one level at a time ===")
print(anime["Shonen"]["One Piece"]["Luffy"][1])

print()
print("=== 2. Loop level 1: categories ===")

for category in anime:
    print(category)

print()
print("=== 3. Loop levels 1-2: categories and titles ===")

for category, titles in anime.items():
    print(category)
    for title in titles:
        print(" -", title)

print()
print("=== 4. Loop ALL levels ===")

for category, titles in anime.items():
    print(category)
    for title, characters in titles.items():
        print("  " + title)
        for name, info in characters.items():
            print("    " + name)
            print("      Description:", info[0])
            print("      Power:", info[1])

print()
print("=== 5. Count every character ===")

count = 0

for titles in anime.values():
    for characters in titles.values():
        for name in characters:
            count = count + 1

print("Total characters:", count)

print()
print("=== 6. Search for a character ===")

search = "Asta"
found = False

for category, titles in anime.items():
    for title, characters in titles.items():
        if search in characters:
            print(search, "is from", title, "(" + category + ")")
            print("Power:", characters[search][1])
            found = True

if found == False:
    print(search, "not found.")
