class Personagem:
    def character(self, nome, vida, pe, nivel):
        self.nome = nome
        self.vida = 15
        self.pe = 10
        self.nivel = 0


def yes_or_no():
    d6 = {
        1 : "No, and...",
        2 : "No",
        3 : "No, but...",
        4 : "Yes, but...",
        5 : "Yes",
        6 : "Yes, and..."
        }
    roll_d6 = int(input("Which value did you get?"))
    print("Oracle answers:\n", d6[roll_d6])

def encounters():
    d20 = {
        1: "a hostile paranormal creature",
        2: "a hostile human",
        3: "Someone is following you",
        4: "a ritual in progress",
        5: "an injured or frightened survivor",
        6: "a suspicious stranger",
        7: "a potential ally",
        8: "an uncooperative witness",
        9: "an unusual animal",
        10: "an unexplained disappearance",
        11: "a disturbing discovery",
        12: "Traces of paranormal activity",
        13: "an abandoned personal belonging",
        14: "a mysterious sound or voice",
        15: "an environmental hazard",
        16: "a sudden equipment malfunction",
        17: "an unexpected message",
        18: "Someone asking for help",
        19: "an important clue",
        20: "Nothing unusual happens"
    }
    roll_d20 = int(input("Roll your D20 and enter the result: "))
    print("Oracle answers:\n", d20[roll_d20])

def locations():
    locations = {
        1: "an abandoned house",
        2: "a small rural village",
        3: "an isolated farm",
        4: "a dense forest",
        5: "an underground tunnel",
        6: "an abandoned hospital",
        7: "a cemetery",
        8: "a church or chapel",
        9: "a police station",
        10: "a library or archive",
        11: "a school",
        12: "a hotel or roadside motel",
        13: "a Research laboratory",
        14: "an abandoned factory",
        15: "a lake or riverside",
        16: "a cave",
        17: "a remote cabin",
        18: "a gas station",
        19: "a warehouse",
        20: "a private residence",
        21: "a bar or restaurant",
        22: "an old mansion",
        23: "an abandoned mine",
        24: "a hidden ritual site"
    } 

    locations_answers = int(input("Roll your D24 and enter the result: "))
    print("Oracle answers:\n You found ", locations[locations_answers])

def locations_conditions():
    locations_con = {
    1: "Recently abandoned",
    2: "Occupied",
    3: "Damaged",
    4: "Well preserved",
    5: "Partially destroyed",
    6: "Suspiciously clean",
    7: "Under surveillance",
    8: "Paranormally altered"
    }

    locations_con_answers = int(input("Roll your D28 and enter the result: "))
    print("Oracle anwers it is:\n  ", locations_con[locations_con_answers])



while True:
    acao_user = int(input('''Oracle: What do you wanna know?
            1 = yes or no
            2 = locations
            3 = location conditions
            4 = encounters
            5 = exit the oracle   
    '''))

    if  acao_user == 1:
        yes_or_no()
    elif acao_user == 2:
        locations()
    elif acao_user == 3:
        locations_conditions()
    elif acao_user == 4:
        encounters()
    elif acao_user == 5:
        break
    
