GameState = True

LOCATIONS = {
    "Carriage 1": {
        "name": "Carriage 1 - Conductor's Room",
        "description": "The conductor's room is boiling hot. Glass walls dominate the space and in the middle is a control panel. Nothing special.",
        "exits": {"back": "Carriage 2 - Amenities"},
        "items": ["map"],
    },

    "Carriage 2": {
        "name": "Carriage 2 - Amenities",
        "description": "The carriage is a long hallway with two rooms on either side, male and female bathrooms. You can enter both.",
        "exits": {"front": "Carriage 1 - Conductor's Room", "back": "Carriage 3 - Dining Hall"},
        "items": ["map"],
    },

    "Carriage 3": {
        "name": "Carriage 3 - Dining Hall",
        "description": "The carriage smells of expensive cuts of steak and caviar. There is an empty wine glass thrown haphazardly beside the body, and something glinting underneath his chair.",
        "exits": {"front": "Carriage 2 - Dining Hall", "back": "Carriage 4 - Passenger Carriage"},
        "items": ["map"],
    },
    
    "Carriage 4": {
        "name": "Carriage 4 - Passenger Carriage",
        "description": "The carriage is where all the suspects are. Each suspect is gathered around individual tables in the carriage. They eye you suspiciously.",
        "exits": {"forward": "Carriage 3 - Dining Hall"},
        "items": ["map"],
    }
}


class Items:
    def __init__(self, itemName, description, use, contents):
        self.item = itemName
        self.itemDescription = description
        self.itemUse = use
        self.contents = contents 

class Characters:
    def __init__(self, characterName, description, role):
        self.character = characterName
        self.description = description
        self.role = role
        
class Player(Characters):
    def __init__(self, name):
        super().__init__(name)
        self.description = "Called to investigate the scene."
        self.role = "The Detective"
        self.tolerance = 100

    def checkStatus(self):
        if self.tolerance < 0:
            print("You can't take this anymore. You leave the train.")


#items sub classes      
class SuicideNote(Items):
    def __init__(self, name):
        super().__init__(name)
        self.item = SuicideNote
        self.itemDescription = "A crumpled up piece of paper lies at the old man's feet."
        self.use = "read"
        self.contents = """Dearest family of mine,
        I am writing this note to tell you all that in my old age, I have had enough of this world. This is to be my final meeting with you all, and I hope you find my will well, and you enjoy the party.
        Would you like to ask the suspects about this?"""

class Knife(Items):
    def __init__(self, name):
        super().__init__(name)
        self.item = Knife
        self.itemDescription = "Under the front seat, a knife has been found."
        self.use = "pick"
        self.contents = "The knife is clean. No scratches, no blood. It seems to be new. Would you like to keep it as evidence?"

class Glass(Items):
    def __init__(self, name):
        super().__init__(name)
        self.item = Glass
        self.itemDescription = "An emptied wine glass lies beside the old man's open hands."
        self.use = "pick"
        self.contents = "There are remains of red wine in the glass. Would you like to test the contents?"
    

#characters sub classes (suspects)
class Suspect(Characters):
    def __init__(self, name, description, role):
        super().__init__
        self.character = name
        self.description = description
        self.role = role
        self.is_guilty = False
        self.is_alive = True
        self.flattery = 100
        self.patience = 100
        self.respect = 100
        self.defense = 100


        def interrogate(self, method):
            if method == "flattery":
                effect = self.flattery
                print(f"You use flattery on {self.character}.")

            elif method == "aggressiveness":
                effect = self.patience
                print(f"You use aggressiveness on {self.character}.")

            elif method == "professionalism":
                effect = self.respect
                print(f"You use professionalism while interrogating {self.character}.")

            else:
                print("Try again with a valid interrogation method.")
                return
            
            self.defense -= effect
            print(f"{self.character}'s drops by {effect}.")
            print(f"Defense level: {self.effect}")

    
class John(Suspect):
    def __init__(self, name):
        super().__init__(name)
        self.is_alive = False


class Scarlett(Suspect):
     def __init__(self, name):
        super().__init__(name)
        self.flattery = 30
        self.patience = 5
        self.respect = 10  

class Guy(Suspect):
    def __init__(self, name):
        super().__init__(name)
        self.flattery = 10
        self.patience = 5
        self.respect = 20

class Linda(Suspect):
    def __init__(self, name):
        super().__init__(name)
        self.flattery = 20
        self.patience = 10
        self.respect = 15

class Barthomolew(Suspect):
    def __init__(self, name):
        super().__init__(name)
        self.flattery = 0
        self.patience = 40
        self.respect = 10

class Alan(Suspect):
    def __init__(self, name):
        super().__init__(name)
        self.flattery = 10
        self.patience = 5
        self.respect = 30
   


john = Suspect("John Smith", "The old rich guy who hosted this damned party.", "The Host")
scarlett = Suspect("Scarlett Smith", "probably too young to be drinking wine", "The Wife")
mike = Suspect("Mike Wagner", "He appeared at dinner 5 years ago and kept coming back.", "That Random Guy")
linda = Suspect("Linda Thrombrey", "John Smith's ex-wife. Probably the most fashionable woman alive. Hasn't spoken to anyone since arriving.", "The Ex-Wife")
barthomolew = Suspect("Barthomolew Smith", "John Smith's younger brother. He was dealt a crappy hand from birth, and is still sour about it to this day.", "The Infamously Envious Brother")
alan = Suspect("Alan Smith", "John Smith and Linda Thrombey's son. Older than John Smith's new wife. Ran away from home when he was 15 but came back for the will.", "The Prodigal Son")

# ------------------------------------- mainline program 

print("""
      

You are one of the best detectives in your county.
Two nights ago, John Smith, a socialite with a controversial past, recieved a handwritten death threat. The family was stricken. 
You, detective, have been called to investigate, and will spend the night on the family's private train. It is your job to investigate and prevent the awful things that may happen, or risk your reputation.
Your choice.
      """)

print('''press (s)tart. If you dare.
      
      ''')

action = input("> ")


if action == 's' or 'start':

    print(''' 
    
Night 1. 11pm.  
          
You hear a scream. A loud thud echos through the train. But you're snug as a bug in a rug.
Do you want to investigate?  
        ''')

    action = input("> ").lower()

    if 'yes' in action:
        current_location = LOCATIONS["Carriage 3"]
        print('''



You head to the dining hall. John Smith lies dead on the floor, foaming at the mouth. Something shiny glints beneath his chair. 
You take some notes. 
No one else is in the room. 
              
By morning, police have registered the death. You have been stopped at a discreet location closed to the public. 
No one gets in, no one gets out.
              
You start your investigation in the front carriage of the train.              

There are 6 suspects: Scarlett Smith, Mike Wagner, Linda Thrombrey, Barthomolew Smith, and Alan Smith.

Would you like information on them?
              
              
              ''')
        
        action = input("> ").lower()

        if 'yes' in action:
            print("Who would you like information on?")
            suspect = input("> ").lower()

            while suspect != 'back':
                if "scarlett" in suspect:
                    print(scarlett.character)
                    print(scarlett.role)
                    print(scarlett.description)

                elif "mike" in suspect:
                    print(mike.character)
                    print(mike.role)
                    print(mike.description)

                elif "linda" in suspect:
                    print(linda.character)
                    print(linda.role)
                    print(linda.description)

                elif "barthomolew" in suspect:
                    print(barthomolew.character)
                    print(barthomolew.role)
                    print(barthomolew.description)

                elif "alan" in suspect:
                    print(alan.character)
                    print(alan.role)
                    print(alan.description)

                elif "bartholomew" in suspect:
                    print("You spelt it wrong. It's spelt Barthomolew (BART-THO-MO-LOO) and he hates it. His dad was drunk when signing his birth certificate. Honestly it's a miracle he even got that close.")

                else:
                    print("Try again with the character's name this time. Or you can go back to the game by saying 'back'. ")

                suspect = input(''' 
Who would you like information on? (or 'back' to exit) 
> ''')

        elif 'no' in action:
            print("You start in the front carriage of the train.")
            current_location = LOCATIONS["Carriage 1"]
            
        else:
            print("It's a yes or no question. Try again.")
        
    elif 'no' in action:
        print('''You stay in your cabin. Rest well, lazy bum. ''') # second string of events TO FILL IN

    else:
        print("Try again. It's a yes or no question.")
        
        
    current_location = LOCATIONS["Carriage 1"]
    print(LOCATIONS["Carriage 1"]["name"])
    print(LOCATIONS["Carriage 1"]["description"])
   
    while True:

        while current_location == LOCATIONS["Carriage 1"]:
        
            nextAction = input("> ").lower()
            
            if "back" in nextAction:
                current_location = LOCATIONS["Carriage 2"]
                print(LOCATIONS["Carriage 2"]["name"])
                print(LOCATIONS["Carriage 2"]["description"])
            
            elif "search" in nextAction:
                print("You search the Conductor Carriage. The only thing you find is a used tissue.")
                    
            elif "forward" in nextAction:
                print("You're in the front carriage. I don't know what you're trying to do honestly.")
                
            else:
                print("You cannot do that. Try 'forward', 'back' or 'search'. ")
        
        while current_location == LOCATIONS["Carriage 2"]:
            
            nextAction = input("> ").lower()
            
            if "back" in nextAction:
                current_location = LOCATIONS["Carriage 3"]
                print(LOCATIONS["Carriage 3"]["name"])
                print(LOCATIONS["Carriage 3"]["description"])

            elif "search" in nextAction:
                print("You search the amenities.")
                    
            elif "forward" in nextAction:
                current_location = LOCATIONS["Carriage 1"]
                print(LOCATIONS["Carriage 1"]["name"])
                print(LOCATIONS["Carriage 1"]["description"])
                
            else:
                print("You cannot do that. Try 'forward', 'back' or 'search'. ")

        while current_location == LOCATIONS["Carriage 3"]:
            
            nextAction = input("> ").lower()
            
            if "back" in nextAction:
                current_location = LOCATIONS["Carriage 4"]
                print(LOCATIONS["Carriage 4"]["name"])
                print(LOCATIONS["Carriage 4"]["description"])

            elif "search" in nextAction:
                print("You search the Dining Hall. You find an empty wine glass with mysterious residue on its rim, and a polished kitchen knife.")
                    
            elif "forward" in nextAction:
                current_location = LOCATIONS["Carriage 2"]
                print(LOCATIONS["Carriage 2"]["name"])
                print(LOCATIONS["Carriage 2"]["description"])
                
            else:
                print("You cannot do that. Try 'forward', 'back' or 'search'. ")

        while current_location == LOCATIONS["Carriage 4"]:
            
            nextAction = input("> ").lower()
            
            if "back" in nextAction:
                print("You have reached the back carriage. You cannot go past it.")

            elif "interrogate" in nextAction:
                print("Who would you like to interrogate?")
                suspectName = input("> ").lower()

                suspects = {
                    "scarlett": scarlett,
                    "barthomolew": barthomolew,
                    "alan": alan,
                    "mike": mike,
                    "linda": linda
                }

                if suspectName in suspects:
                    suspect = suspects[suspectName]

                    print("How would you like to interrogate the suspect?")
                    action = input("> ").lower()

                    while suspect != 'back':

                        if action in ["f", "flattery"]:
                            suspect.interrogate("flattery")

                        elif action in ["a", "aggressive"]:
                            suspect.interrogate("aggressive")

                        elif action in ["p", "professional"]:
                            suspect.interrogate("professional")

                        else:
                            print("Invalid interrogation method.")

                    else:
                        print("That suspect doesn't exist.")

                
            elif "search" in nextAction:
                print("You search the Passenger Carriage.")
                    
            elif "forward" in nextAction:
                current_location = LOCATIONS["Carriage 3"]
                print(LOCATIONS["Carriage 3"]["name"])
                print(LOCATIONS["Carriage 3"]["description"])
                
            else:
                print("You cannot do that. Try 'forward', 'back' or 'search'. ")


else:
    print("Invalid input. You're either scared or stupid. ")















