class BaseCharacter:
    def __init__(self, name, health, block_mult):
        self.class_name = name
        self.health = health
        self.max_health = health
        self.block_reduction = block_mult
        self.is_blocking = False
        self.is_dodging = False

    def take_damage(self, damage):
        if self.is_dodging:
            self.is_dodging = False
            return f"{self.class_name} dodged the attack"

        if self.is_blocking:
            self.is_blocking = False
            damage_taken = damage * self.block_reduction
            blocked_damage = damage - damage_taken

            if self.health > damage_taken:
                self.health -= damage_taken
                return (
                    f"{self.class_name} blocked {blocked_damage:g} damage; "
                    f"{damage_taken:g} damage taken"
                )

            self.health = 0
            return f"{self.class_name} has been defeated"

        if self.health > damage:
            self.health -= damage
            return f"{self.class_name} has taken {damage:g} damage"

        self.health = 0
        return f"{self.class_name} has been defeated"

    def block(self):
        self.is_blocking = True
        return f"{self.class_name} is blocking"

    def dodge(self):
        self.is_dodging = True
        return f"{self.class_name} is dodging the next attack"

    def deal_damage(self, damage, target):
        return target.take_damage(damage)

    def heal(self, amount):
        old_health = self.health
        self.health = min(self.max_health, self.health + amount)
        healed = self.health - old_health
        return f"{self.class_name} healed {healed:g} health"


class Warrior(BaseCharacter):
    def __init__(self):
        super().__init__("Warrior", 350, 0.5)
        self.moveset = {
            "Slash": 50,
            "Heavy Slash": 100,
            "Block": 0,
            "Heal": 15,
        }


class Tank(BaseCharacter):
    def __init__(self):
        super().__init__("Tank", 500, 0.2)
        self.moveset = {
            "Slash": 20,
            "Shield Bash": 40,
            "Block": 0,
            "Heal": 30,
        }


class Mage(BaseCharacter):
    def __init__(self):
        super().__init__("Mage", 200, 0.8)
        self.moveset = {
            "Fireball": 100,
            "Lightning": 150,
            "Block": 0,
            "Heal": 50,
        }


class Rogue(BaseCharacter):
    def __init__(self):
        super().__init__("Rogue", 150, 0.6)
        self.moveset = {
            "Stab": 100,
            "Backstab": 200,
            "Dodge": 0,
            "Heal": 15,
        }
