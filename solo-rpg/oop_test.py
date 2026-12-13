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

