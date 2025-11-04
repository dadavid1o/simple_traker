class Analyzer:
    def __init__(self):
        self.data = [] 
    
    def increment(self):
        
        import random
        self.data.append(random.randint(1, 100))
    def get_min_value(self):
        if not self.data:
            return 0
        return min(self.data)

    def get_max_value(self):
        if not self.data:
            return 0
        return max(self.data)
    
    def get_average(self):
        if not self.data:
            return 0
        return round(sum(self.data) / len(self.data), 2)
    
    def save_to_file(self):
        with open("../data.txt", "w") as f:
            f.write(f"Текущая длина данных: {len(self.data)}")
    
    def reset(self):  
        self.data = []
        print("Данные сброшены.")
          
    def __str__(self):
        return f"Current number of data points: {len(self.data)}"