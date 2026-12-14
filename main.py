# When the Mountain Calls — ASCII roguelike entrypoint shim.
# The game itself is index.html (open in a desktop browser):
# seeded mountain pass, recover the relic (*), gear (!) lets you
# pass the beast (B), death ends the run. No network, no assets.
# Keyboard: arrows or WASD, one turn per keypress.
import os


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    print(os.path.join(here, "index.html"))


if __name__ == "__main__":
    main()
