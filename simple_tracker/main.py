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
        
        print(f"Итерация {iteration}. {t}") 
        
        if iteration % 5 == 0:
            t.save_to_file()
        
        if iteration % 20 == 0:
            t.reset()

        time.sleep(interval)

if __name__ == "__main__":
    main()