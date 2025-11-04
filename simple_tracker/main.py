import time

from simple_tracker.analyzer import Analyzer


def read_interval():
    with open('config/config.txt', 'r') as f:
        for line in f:
            line = line.strip()
            if '=' in line:
                key, value = line.split('=', 1)
                if key.strip() == 'interval':
                    return int(value.strip())
    return 2 
def main():
    t = Analyzer() 
    interval = read_interval()
    
    print(f"Анализатор запущен. Интервал: {interval} сек.")

    iteration = 0
    while True:
        iteration += 1
        
        t.increment() 
        
        print("-" * 30)
        print(f"Итерация {iteration}. Всего точек: {len(t.data)}") 
        
        latest_data = t.data[-5:]
        print(f"Последние 5 значений: {latest_data}")
        
        min_val = t.get_min_value()
        max_val = t.get_max_value()
        avg_val = t.get_average()
        
        print(f"Статистика: MIN={min_val}, MAX={max_val}, AVG={avg_val}")
        print("-" * 30)
        
        if iteration % 5 == 0:
            t.save_to_file()
        
        if iteration % 20 == 0:
            t.reset()

        time.sleep(interval)

if __name__ == "__main__":
    main()