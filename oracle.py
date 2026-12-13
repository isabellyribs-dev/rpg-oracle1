class Personagem:
    def character(self, nome, vida, pe, nivel):
        self.nome = nome
        self.vida = 15
        self.pe = 10
        self.nivel = 0

from tables import yes_or_no_table
from tables import encounters_table
from tables import locations_conditions_table
from tables import locations_table
from tables import mensagens

from npc import npc_personality_table
from npc import npc_motivation_noun_table
from npc import npc_motivation_verb_table
from npc import npc_occupation_table
from npc import NPC, search_npc, remove_npc, edit_npc, show_all_npc

    
def oracle(table, message):
    while True:
            try:
                roll = int(input(message))
                return table[roll]
            except ValueError:    
                print("Invalid input. Try again")
        
            except KeyError:
                print("Invalid number input. Try again")
    
  

#MAIN MENU 
while True:  
    try:
        acao_user = int(input("\nOracle: What do you wanna know?\n1 = yes or no\n2 = locations and its conditions\n3 = encounters\n4 = NPC MENU\n0 = exit\n"))
        
        if  acao_user == 1:
            answer = oracle(yes_or_no_table, mensagens[6])
            print(answer)
        elif acao_user == 2:
            place = oracle(locations_table, mensagens[24])
            condition = oracle(locations_conditions_table, mensagens[8])
            print(f"\nYou found {place}. It appears to be {condition.lower()}")
        elif acao_user == 3:
            encounter = oracle(encounters_table,mensagens[20])
            print(f"\nYou encoutered {encounter}")

        elif acao_user == 4:
            while True:
                print("=== NPC MENU ===")
                try:
                    user_action_npc = int(input("1.Generate NPC\n2.Show all NPC\n3.Search NPC\n4.Edit NPC\n5.Remove NPC\n6.Return to main menu"))
                    if user_action_npc == 1:
                        motivations = []
                        name = input("\nWhat is their name? ")
                        npc_ocupation = oracle(npc_occupation_table,"\nOccupation - Roll your D100: ")
                        npc_personality = oracle(npc_personality_table,"\nPersonality - Roll your D100: ")
                        npc_level = int(input("\nHow detailed is this npc?\n1.Minor\n2.Relevant\n3.Major "))
                            
                        for i in range(npc_level):            
                            npc_m_noun = oracle(npc_motivation_noun_table,"\nMotivation Subject- Roll your D100: ")
                            npc_m_verb = oracle(npc_motivation_verb_table,"\nMotivation Action - Roll your D100: ")
                            motivation = f"{npc_m_verb} {npc_m_noun}"
                            motivations.append(motivation)


                        new_npc = NPC(name, npc_personality, npc_ocupation, motivations)

                        new_npc.show_profile()

                    elif user_action_npc == 2:
                        show_all_npc()
                    elif user_action_npc == 3:
                        search_npc()
                    elif user_action_npc == 4:
                        edit_npc()
                    elif user_action_npc == 5:
                        remove_npc()
                    elif user_action_npc == 6:
                        break
                except ValueError:        
                    print("Invalid input. Insert a valid number")


        elif acao_user == 0:
            break
        else:
            print("Invalid menu option. Try again.")

    except ValueError:
        print("Invalid input. Enter a number.")


