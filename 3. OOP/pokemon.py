
class Pokemon(object):
    def __init__(self, name, type, effectiveAgainst):
        self.name = name
        self.type = type
        self.effectiveAgainst = effectiveAgainst

    def isEffectiveAgainst(self, anotherPokemon):
        return self.effectiveAgainst == anotherPokemon.type


def initializePokemon():
    pokemon = []
    pokemon.append(Pokemon("Bulbasaur", "grass", "water"))
    pokemon.append(Pokemon("Pikachu", "electric", "water"))
    pokemon.append(Pokemon("Charizard", "fire", "grass"))
    pokemon.append(Pokemon("Pidgeot", "flying", "fighting"))
    pokemon.append(Pokemon("Kingler", "water", "fire"))

    return pokemon


pokemon = initializePokemon()

# Wild Pokemon appears
wildPokemon = Pokemon("Oddish", "grass", "water")

# Find the best Pokemon
for p in pokemon:
    if p.isEffectiveAgainst(wildPokemon):
        print("I choose you, " + p.name + "!")
        break
