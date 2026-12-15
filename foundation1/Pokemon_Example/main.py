import pokemon
from play import Play

def main() -> None:
    all_pokemon: list[pokemon.Pokemon] = [pokemon.Pikachu(), pokemon.Bulbasaur(), pokemon.Squirtle(), pokemon.Charmander(), pokemon.Cai()]
    play = Play(all_pokemon)
    play.run()

if __name__ == "__main__":
    main()