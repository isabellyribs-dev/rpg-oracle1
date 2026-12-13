class NPC :
    def __init__(self,name,personality, occupation, motivation):
        self.name = name
        self.personality = personality
        self.occupation = occupation
        self.motivation = motivation

        npc_database.append(self)
        

    def show_profile(self):
        print(f"\nNpc information:\n This is {self.name}. They are some {self.personality} {self.occupation}. Their motives are: ", ", ".join(self.motivation))

def find_npc():
    wanted_npc = input("Who would you like to find?")

    for npc in npc_database:
        if npc.name == wanted_npc:
            npc.show_profile()

           
                    

npc_database = []