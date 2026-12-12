class NPC :
    def __init__(self,name,personality, occupation, motivation):
        self.name = name
        self.personality = personality
        self.occupation = occupation
        self.motivation = motivation

        npc_database.append(self)
        

    def show_profile(self):
        print(f"\nNpc information:\n This is {self.name}. They are some {self.personality} {self.occupation}. Their motives are: ", ", ".join(self.motivation))




def search_npc():
    searched_npc = input("\nWhats the name of the person you are looking for?")
    for npc in npc_database:
         if npc.name.lower().strip() == searched_npc.lower().strip():
            npc.show_profile()
            break   
        
    else:
        print("Npc not found")   
                
def remove_npc():
    removed_npc = input("\nWhat is the name of the npc you want to renove from the database?")
    for npc in npc_database:
        if npc.name.lower().strip() == removed_npc.lower().strip():
            npc_database.remove(npc)
            print("NPC removed\n")
            break
    else:
        print("Npc not found")


def edit_npc():
    change_npc =  input("\nWhich NPC would you like to edit?")
    for npc in npc_database:
        changed_attribute = input("\nWhich attribute would you like to cahnge?\n1. Change name\n1.Change personality\n3. Change occupation\n4. Add motivation\n5. Remove motivation\n0. Cancel")
        





npc_database = []
npc1 = NPC("Luis","Optimistic","Police offcer", ["expand crime"])
npc2 = NPC("Testemunha", "unkown", "frantista",["unkown"])
npc3 = NPC("your mom", "uk", "uk", ["uk"])

for npc in npc_database:
    npc.show_profile()
    

remove_npc()

for npc in npc_database:
    npc.show_profile()
    