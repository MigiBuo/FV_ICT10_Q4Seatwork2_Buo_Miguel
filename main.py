from pyscript import display, document

def add_classmate(e):
    document.getElementById('output').innerHTML = " "
#Classmate1
class Classmate:
    def __init__(self, name, section, favsub):
        self.name = name
        self.section = section
        self.favsub = favsub
        
    Classmate1 = ("Arabella", "Emerald", "Social Studies" )

    def introduction(self):
        return f"Hi! I am {self.name} from {self.section} and my favourite subject is {self.favsub}"
    
#Classmate2
class Classmate:
    def __init__(self, name, section, favsub):
        self.name = name
        self.section = section
        self.favsub = favsub
        
    Classmate2 = ("Rycob", "Emerald", "ICT" )

    def introduction(self):
        return f"Hi! I am {self.name} from {self.section} and my favourite subject is {self.favsub}"
    
#Classmate3
class Classmate:
    def __init__(self, name, section, favsub):
        self.name = name
        self.section = section
        self.favsub = favsub
        
    Classmate3 = ("Emille", "Emerald", "Math" )

    def introduction(self):
        return f"Hi! I am {self.name} from {self.section} and my favourite subject is {self.favsub}"
    
#Classmate4
class Classmate:
    def __init__(self, name, section, favsub):
        self.name = name
        self.section = section
        self.favsub = favsub
        
    Classmate4 = ("Lian", "Emerald", "English" )

    def introduction(self):
        return f"Hi! I am {self.name} from {self.section} and my favourite subject is {self.favsub}"
    
#Classmate5
class Classmate:
    def __init__(self, name, section, favsub):
        self.name = name
        self.section = section
        self.favsub = favsub
        
    Classmate5 = ("Miguel", "Emerald", "Science" )

    def introduction(self):
        return f"Hi! I am {self.name} from {self.section} and my favourite subject is {self.favsub}"

def show_list(e):
    document.getElementById('output').innerHTML = " "

    classmate_introductions = ["Hi! I am Arabella from Emerald and my favourite subject is Social Studies", 
                               "Hi! I am Rycob from Emerald and my favourite subject is ICT",
                               "Hi! I am Emille from Emerald and my favourite subject is Math",
                               "Hi! I am Lian from Emerald and my favourite subject is English",
                               "Hi! I am Miguel from Emerald and my favourite subject is Science"]
    
    for classmate_intros in classmate_introductions:
        display(classmate_intros, target="output")