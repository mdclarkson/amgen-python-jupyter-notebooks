import time
import threading
import secrets

def main():
    threads = [
        threading.Thread(target=target, args=(f'T{i}',))
        for i in range(8)
    ]
    for t in threads:
        t.setDaemon(True)
        t.start()
    while True:
        time.sleep(10)
        print(f'Main thread, checking in...')
    

def target(name):
    print(f'Starting thread {name}')
    while True:
        time.sleep(30 * secrets.SystemRandom().random())
        print(f'Thread {name}, checking in')
    
if __name__ == '__main__':
    main()
