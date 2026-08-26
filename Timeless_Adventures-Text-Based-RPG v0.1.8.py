# Timeless Adventure Text-based RPG

import random
import os
import subprocess

def clear_screen():
    subprocess.run("cls" if os.name == 'nt' else "clear", shell=True)

def start_screen():
    while True:
        clear_screen()
        print("=" * 32)
        print("      TIMELESS ADVENTURES")
        print("=" * 32)
        print("\n           NEW GAME")
        print("\n             LOAD")
        print("\n             EXIT")
        print()
        print("=" * 32)

        choice = input("\nSelect an option: ").capitalize()
        if choice == "New game":
            clear_screen()
            break
        elif choice == "Load":
            print("\nLoad feature is not available yet")
            input("\nPress ENTER to continue: ")
        elif choice == "Exit":
            print("\nExiting the game...")
            exit()
        else:
            print("\nInvalid option. Please try again.")
            input("\nPress ENTER to continue: ")



class player():
    def __init__(self, name, level, baseHealth, health, maxHealth, weapon, weaponType, min_dam, max_dam, exp, max_exp, gold, bag):
        self.name = name
        self.level = level
        self.baseHealth = baseHealth
        self.health = health
        self.maxHealth = maxHealth
        self.weapon = weapon
        self.weaponType = weaponType
        self.min_dam = min_dam
        self.max_dam = max_dam
        self.exp = exp
        self.max_exp = max_exp
        self.gold = gold
        self.bag = {}
    def level_up(self):
        self.level += 1
        self.maxHealth = self.baseHealth + (50 * self.level)
        self.health = self.maxHealth
# Class types
warrior = player("Warrior", 1, 150, 150, 150, "Short Sword", "Sword", 0, 0, 0, 100, 50, {})
wizard = player("Wizard", 1, 75, 75, 75, "Simple Staff", "Staff", 0, 0, 0, 100, 50, {})
rogue = player("Rogue", 1, 100, 100, 100, "Rugged Bow", "Bow", 0, 0, 0, 100, 50, {})
bandit = player("Bandit", 1, 100, 100, 100, "Small Dagger", "Dagger", 0, 0, 0, 100, 50, {})

classes = {
    warrior.name: warrior,
    wizard.name: wizard,
    rogue.name: rogue,
    bandit.name: bandit
}


class weapon():
    def __init__(self, name, weaponType, min_dam, max_dam, shop_amount, price):
        self.name = name
        self.weaponType = weaponType
        self.min_dam = min_dam
        self.max_dam = max_dam
        self.shop_amount = shop_amount
        self.price = price

# Starting Weapons
ShortSword = weapon("Short Sword", "Sword", 10, 50, 0, 50)
SimpleStaff = weapon("Simple Staff", "Staff", 10, 65, 0, 60)
RuggedBow = weapon("Rugged Bow", "Bow", 10, 60, 0, 55)
SmallDagger = weapon("Small Dagger", "Dagger", 10, 25, 0, 30)

# Purchasable Weapons
# Swords
LongSword = weapon("Long Sword", "Sword", 50, 125, 1, 150)
GreatSword = weapon("Great Sword", "Sword", 75, 150, 1, 300)

# Staves
GreatStaff = weapon("Great Staff", "Staff", 50, 150, 1, 175)
AncientStaff = weapon("Ancient Staff", "Staff", 90, 180, 1, 350)

# Bows
StrongBow = weapon("Strong Bow", "Bow", 50, 140, 1, 160)
HardenedBow = weapon("Hardened Bow", "Bow", 80, 175, 1, 300)

#Daggers
HardDagger = weapon("Hard Dagger", "Dagger", 50, 100, 1, 125)
SteelDagger = weapon("Steel Dagger", "Dagger", 65, 150, 1, 200)


StarterWeapons = {
    ShortSword.name: ShortSword,
    SimpleStaff.name: SimpleStaff,
    RuggedBow.name: RuggedBow,
    SmallDagger.name: SmallDagger
}

PurchasableWeapons = {
    # Swords
    LongSword.name: LongSword,
    GreatSword.name: GreatSword,

    # Staves
    GreatStaff.name: GreatStaff,
    AncientStaff.name: AncientStaff,

    # Bows
    StrongBow.name: StrongBow,
    HardenedBow.name: HardenedBow,

    # Daggers
    HardDagger.name: HardDagger,
    SteelDagger.name: SteelDagger
}

class monster():
    def __init__(self, name, level, health, exp, min_dam, max_dam, min_gold, max_gold):
        self.name = name
        self.level = level
        self.health = health
        self.max_health = health
        self.exp = exp
        self.min_dam = min_dam
        self.max_dam = max_dam
        self.min_gold = min_gold
        self.max_gold = max_gold
    def reset(self):
        self.health = self.max_health

# Enemies
Skeleton = monster("Skeleton", 3, 50, 100, 2, 25, 3, 25)
Vampire = monster("Vampire", 5, 100, 200, 10, 50, 12, 75)
Werewolf = monster("Werewolf", 7, 150, 250, 15, 75, 15, 90)

class potion():
    def __init__(self, name, amount, shop_amount, price):
        self.name = name
        self.amount = amount
        self.shop_amount = shop_amount
        self.price = price

# Potions
Small_Potion = potion("Small Potion", 75, 10, 50)
Medium_Potion = potion("Medium Potion", 150, 7, 100)
Large_Potion = potion("Large Potion", 300, 5, 200)


shop_potions = {
    Small_Potion.name: Small_Potion,
    Medium_Potion.name: Medium_Potion,
    Large_Potion.name: Large_Potion
}

def buy_items(player):
    while True:
        # Refreshes the screen with correct item amount after every purchase
        subprocess.run("cls" if os.name == 'nt' else "clear", shell=True)
        potions = [Small_Potion, Medium_Potion, Large_Potion]
        weapons = [ShortSword, SimpleStaff, RuggedBow, SmallDagger, 
                   LongSword, GreatSword, GreatStaff, AncientStaff,
                   StrongBow, HardenedBow, HardDagger, SteelDagger]
        print("\n--------- SHOP ---------")
        print("{:19} {}".format("Gold: ", player.gold))
        print("=" * 24)
        print("\n******** POTION ********")
        print()
        print("=" * 24)
        print("{:8} {} {}".format("Name: ", "Amount: ", "Price:"))
        print("-" * 24)
        for potion in potions:
            if potion.shop_amount > 0:
                print("{:17} {}| {}".format(potion.name, potion.shop_amount, potion.price))
        print("="*24)
        print("\n******* WEAPONS *******")
        print()
        print("=" * 24)
        print("{:8} {} {}".format("Name: ", "Amount: ", "Price:"))
        print("-" * 24)
        for weapon in weapons:
            if weapon.shop_amount > 0:
                if weapon.weaponType == player.weaponType:
                    print("{:17} {}| {}".format(weapon.name, weapon.shop_amount, weapon.price))
        print("=" * 24)
        
        
        purchase_sell = input("\nWould you like to Buy or Sell an item? ").capitalize()
        if purchase_sell == "Sell":
            sell_price = 0
            
            subprocess.run("cls" if os.name == 'nt' else "clear", shell=True)
            print("\n========== BAG ==========")
            print("{:19} {}".format("Gold: ", player.gold))
            print("=" * 25)
            print("{:9} {} {}".format("Name: ", "Amount: ", "Price:"))
            print("-" * 25)
            for item_name, details in player.bag.items():
                amount = details[0]
                price = details[1]
                print("{:18} {}| {}".format(item_name, amount, price))
            print("=" * 25)

            sell_option = input("What item would you like to sell? ").title()
            if sell_option not in player.bag:
                print("You don't have that item")
                print("\nPress ENTER to continue: ")
                input()
            elif sell_option in shop_potions:
                print("You cannot sell potions")
                print("\nPress ENTER to continue: ")
                input()
            else:
                sell_price = player.bag[sell_option][1]
                sell_confirm = input("You want to sell {} for {} gold? ".format(sell_option, sell_price)).capitalize()
                if sell_confirm == "Yes":
                    player.gold += sell_price
                    player.bag[sell_option][0] -= 1
                    if player.bag[sell_option][0] == 0:
                        del player.bag[sell_option]
                    if sell_option in StarterWeapons:
                        StarterWeapons[sell_option].shop_amount += 1
                    elif sell_option in PurchasableWeapons:
                        PurchasableWeapons[sell_option].shop_amount += 1
                    
                    print("\nYou sold {} for {} gold".format(sell_option, sell_price))
                    print("\nYou now have {} gold".format(player.gold))
                    print("\nPress ENTER to continue: ")
                    input()
                elif sell_confirm == "No":
                    continue
        
        elif purchase_sell == "Buy":
            purchase_choice = input("Please select an item to buy: ").title()

            bought_item = None

            if purchase_choice in shop_potions:
                bought_item = shop_potions[purchase_choice]
                item_price = bought_item.price
            elif purchase_choice in PurchasableWeapons:
                bought_item = PurchasableWeapons[purchase_choice]
                item_price = bought_item.price
            elif purchase_choice in StarterWeapons:
                bought_item = StarterWeapons[purchase_choice]
                item_price = bought_item.price

            if bought_item == None:
                print("That is not a valid purchase")
                continue

            if bought_item.shop_amount >= 1:
                if player.gold >= bought_item.price:
                    print("\nYou purchased {} for {} gold".format(bought_item.name, bought_item.price))
                    player.gold -= bought_item.price
                    print("You have {} gold left".format(player.gold))
                    bought_item.shop_amount -= 1
                    if bought_item.name in player.bag:
                        player.bag[bought_item.name][0] += 1
                    else:
                        player.bag[bought_item.name] = [1, bought_item.price]
                    print("\nPress enter to continue")
                    input()

                else:
                    print("\nYou don't have enough gold for that item: PRESS ENTER")
                    input()

            else:
                print("\nThat item is out of stock: PRESS ENTER")
                input()

        elif purchase_sell == "No":
            clear_screen()
            break

def open_bag(player):
    while True:
        clear_screen()
        print("\n========== BAG ==========")
        print("{:19} {}".format("Gold: ", player.gold))
        print("=" * 25)
        print("{:9} {} {}".format("Name: ", "Amount: ", "Price:"))
        print("-" * 25)
        for item_name, details in player.bag.items():
            amount = details[0]
            price = details[1]
            print("{:18} {}| {}".format(item_name, amount, price))
        print("=" * 25)

        
        use_bag = input("\nDrink Potion or Equip Weapon (Type 'No' to close): ").title()
        # Drinking a potion
        if use_bag == "Drink Potion":
            potion_choice = input("Select a potion: ").title()
            chosen_potion = None
            if potion_choice in shop_potions:
                chosen_potion = shop_potions[potion_choice]

            elif chosen_potion == None:
                print("That is not a valid option")
                continue
                
            if chosen_potion.name not in player.bag or player.bag[chosen_potion.name][0] <= 0:
                print("You dont have that potion")
                print("\nPress ENTER to continue: ")
                input()
            elif player.health == player.maxHealth:
                print("You cant use another potion right now")
                print("Press ENTER to continue: ")
                input()
            else:
                print("\n You drank a {}".format(chosen_potion.name))
                print("You healed for {}".format(min(chosen_potion.amount, player.maxHealth - player.health)))
                player.health = min(player.health + chosen_potion.amount, player.maxHealth)
                print("Your health is now {}/{}".format(player.health, player.maxHealth))
                player.bag[chosen_potion.name][0] -= 1
                if player.bag[chosen_potion.name][0] <= 0:
                    del player.bag[chosen_potion.name]
                print("Press ENTER to continue: ")
                input()
                
        # Equipping and Swapping out equipped weapon
        elif use_bag == "Equip Weapon":
            weapon_choice = input("Select a Weapon: ").title()
            chosen_weapon = None
            equipped_weapon = None


            if weapon_choice in StarterWeapons:
                chosen_weapon = StarterWeapons[weapon_choice]
            elif weapon_choice in PurchasableWeapons:
                chosen_weapon = PurchasableWeapons[weapon_choice]
            elif chosen_weapon == None:
                print("That is not a valid option")
                continue
                
            if chosen_weapon.name != StarterWeapons or chosen_weapon.name != PurchasableWeapons:
                if player.weapon in StarterWeapons:
                    equipped_weapon = StarterWeapons[player.weapon]
                    if player.weapon in player.bag:
                        player.bag[player.weapon][0] += 1
                    else:
                        player.bag[player.weapon] = [1, equipped_weapon.price]
                elif player.weapon in PurchasableWeapons:
                    equipped_weapon = PurchasableWeapons[player.weapon]
                    if player.weapon in player.bag:
                        player.bag[player.weapon][0] += 1
                    else:
                        player.bag[player.weapon] = [1, equipped_weapon.price]
                        
            player.weapon = chosen_weapon.name
            player.min_dam = chosen_weapon.min_dam
            player.max_dam = chosen_weapon.max_dam
            del player.bag[chosen_weapon.name]
                
        elif use_bag == "No":
            break 
# The fighting sequence for enemies
def battle(player, enemy):
    while True:
        clear_screen()
        damage = input("\nAttack {}? ".format(enemy.name)).capitalize()
        if damage == "Yes":
            player_damage = random.randint(player.min_dam, player.max_dam)
            enemy.health -= player_damage
            print("\n{} took {} damage ".format(enemy.name, player_damage))
            print("The {} has {}/{} health left ".format(enemy.name, enemy.health, enemy.max_health))

            if enemy.health >= 1:
                enemy_damage = random.randint(enemy.min_dam, enemy.max_dam)
                print("\nThe {} attacks you for {}".format(enemy.name, enemy_damage))
                player.health -= enemy_damage
                print("You have {}/{} health left".format(player.health, player.maxHealth))
                input("Press ENTER to continue ")
            if player.health <= 0:
                print("You have been defeated")
                input("Press ENTER to continue ")
                break
            
            if enemy.health <= 0:
                clear_screen()
                print("\nYou defeated the {}".format(enemy.name))
                player.exp += enemy.exp
                enemy.reset()
                
                
                # Gaining gold from victory
                victory_gold = random.randint(enemy.min_gold, enemy.max_gold)
                player.gold += victory_gold
                print("You gained {} Gold".format(victory_gold))
                print("You now have {} Gold".format(player.gold))
                print("\n{}/{} Exp".format(player.exp, player.max_exp))
                input("\nPress ENTER to continue ")
                break
        elif damage == "No":
            clear_screen()
            print("You ran away safely")
            input("\nPress ENTER to continue ")
            break


# --- GAME START ---
clear_screen()
start_screen()
print("""Welcome to Timeless Adventure! You take up the mantle of a hero
who has gotten call from the king to take down Ingril the Dark Lord. """)

start = input("\nWould you like to start your adventure? 'Yes' or 'No' ").capitalize()

if start == "Yes":

    # Creating a Character
    while True:
        print("What class would you like the be? ")
        print("\n{}".format(list(classes.keys())))
        class_select = input("\nSelect your class: ").capitalize()
        if class_select in classes:
            player = classes[class_select]
            if player.weapon in StarterWeapons:
                weapon_equip = StarterWeapons[player.weapon]
                player.min_dam = weapon_equip.min_dam
                player.max_dam = weapon_equip.max_dam
            clear_screen()
            break
        else:
            print("That is not a playable class")
    print("""    You begin your adventure in the Dark Woods 
    around Dark Lord Ingrils' Castle. Monsters seem to
    be wandering about on the grounds. Be careful as 
    you fight them. Many of them are powerful.""")
    print("\nPress ENTER to continue")
    input()

    while True:
        # Gaining Exp
        option = input("\nChoose: Attack, Bag, Shop, Quit: ").capitalize()
        if option == "Bag":
            open_bag(player)
            
        elif option == "Shop":
            buy_items(player)
        
        elif option == "Attack":
            monster_list = [Skeleton, Vampire, Werewolf]
            enemy = random.choice(monster_list)
            print("\nA {} has appeared.".format(enemy.name))
            if enemy.level > player.level:
                print("A level {} {} has appeared. You are level {}.".format(enemy.level, enemy.name, player.level))
                fight_anyway = input("Fight anyway? Yes or No: ").capitalize()
                if fight_anyway == "Yes":
                    battle(player, enemy)
                else:
                    print("You got away Safely.")
            else:
                battle(player, enemy)
            
        elif option == "Quit":
            break

        if player.health <= 0:
            break
            # Leveling Up
        if player.exp >= player.max_exp:
            player.level_up()
            print("\nYou leveled up to {}! \nYour health is now {}".format(player.level, player.health))

            
            # resetting exp to 0 and increasing required exp
            player.exp -= player.max_exp
            player.max_exp += player.max_exp
            print("{} out of {} Exp".format(player.exp, player.max_exp))
