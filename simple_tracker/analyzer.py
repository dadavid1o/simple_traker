class Analyzer:
    def __init__(self):
        self.data = [] 
    
    def increment(self):
        
        import random
        self.data.append(random.randint(1, 100))
    
    def save_to_file(self):
        with open("../data.txt", "w") as f:
            f.write(f"Текущая длина данных: {len(self.data)}")
    
    def reset(self):  
        self.data = []
        print("Данные сброшены.")
          
    def __str__(self):
        return f"Current number of data points: {len(self.data)}"