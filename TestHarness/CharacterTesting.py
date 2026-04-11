from Objects.Character import Character
from Objects.PlayerCharacter import PlayerCharacter

# ── Quick demo ────────────────────────────────────────────────────
if __name__ == "__main__":
    hero = PlayerCharacter(name="Arthur", hp=80, max_hp=100)
    hero.stats.stg = 3
    hero.stats.dex = 4
    hero.stats.wis = 1
    hero.stats.con = 2
    hero.status(True)  # Arthur  —  HP: 80 / 100

    attack = 75
    print(f"\n{hero.name} attacked for {attack}")
    hero.decrement_hp(attack)
    hero.status()

    heal = 25
    print(f"\n{hero.name} healed for {heal}")
    hero.increment_hp(heal)
    hero.status()

    hero.increment_hp(999)  # Clamps at max
    hero.status()  # Arthur  —  HP: 100 / 100

    hero.decrement_hp(40)  # HP is now 60
    msg = hero.set_max_hp(50)  # New max < current HP → clamp + warn
    if msg:
        print(msg)
    hero.status()  # Arthur  —  HP: 50 / 50

    msg = hero.set_max_hp(200)  # Fine — no warning
    print(f"Warning returned: {msg}")  # None
    hero.status()  # Arthur  —  HP: 50 / 200