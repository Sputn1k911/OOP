import random


class Hero:
    def __init__(self, name, lvl, health, strenght):
        self.name = name
        self.lvl = lvl
        self.health = health
        self.strenght = strenght

    def greet(self):
        print(f'Меня зовут {self.name} | Мой уровень {self.lvl}!')

    def attack(self):
        self.strenght -= 1
        print(f'{self.name} наносит удар!!! '
              f'Сила героя уменьшена на 1, '
              f'сейчас она равна {self.strenght}')

    def rest(self):
        self.health += 1
        print(f'{self.name} отдыхает. '
              f'Здоровье увеличено на 1, '
              f'сейчас оно равно {self.health}')


class Warrior(Hero):
    def __init__(self, name, lvl, health, strenght, stamina):
        super().__init__(name, lvl, health, strenght)
        self.stamina = stamina

    def attack(self):
        self.strenght -= 10
        self.stamina -= 10
        print(f'{self.name} атакует мечом!!! '
              f'Сила воина уменьшена на 10, '
              f'стамина воина уменьшена на 10')


class Mage(Hero):
    def __init__(self, name, lvl, health, strenght, mana):
        super().__init__(name, lvl, health, strenght)
        self.mana = mana

    def attack(self):
        self.strenght -= 10
        self.mana -= 10
        print(f'{self.name} кастует заклинание!!! '
              f'Сила мага уменьшена на 10, '
              f'мана мага уменьшена на 10')


class Assassin(Hero):
    def __init__(self, name, lvl, health, strenght, stealth):
        super().__init__(name, lvl, health, strenght)
        self.stealth = stealth

    def attack(self):
        self.strenght -= 10
        self.stealth -= 10
        print(f'{self.name} наносит удар из тени!!! '
              f'Сила ассасина уменьшена на 10, '
              f'скрытность ассасина уменьшена на 10')


warrior = Warrior('Warrior', 10, 130, 80, 55)
mage = Mage('Mage', 10, 90, 60, 100)
assassin = Assassin('Assassin', 10, 105, 80, 75)

heroes = {
    'warrior': warrior,
    'mage': mage,
    'assassin': assassin,
}

# кто кого побеждает
wins = {
    'Warrior': 'Assassin',
    'Assassin': 'Mage',
    'Mage': 'Warrior',
}


def fight(player, enemy):
    print(f'\nВы выбрали: {player.name}')
    print(f'Противник: {enemy.name}')

    if player.name == enemy.name:
        print('Ничья!')
    elif wins[player.name] == enemy.name:
        print(f'{player.name} победил!')
    else:
        print(f'{enemy.name} победил!')


def main():
    while True:
        choice = input('Выберите героя: Warrior / Mage / Assassin\n> ').strip().lower()
        if choice in heroes:
            break
        print('Такого героя нет, попробуйте ещё раз.\n')

    player = heroes[choice]
    enemy = random.choice(list(heroes.values()))
    fight(player, enemy)


if __name__ == '__main__':
    main()