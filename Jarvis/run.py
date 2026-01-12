import multiprocessing
import subprocess


# Process 1: Jarvis UI
def startJarvis():
    print("Process 1 is running.")
    from main import start
    start()


# Process 2: Hotword listener
def listenHotword():
    print("Process 2 is running.")
    from engine.features import hotword # pyright: ignore[reportMissingImports]
    hotword()


# Start both processes (WINDOWS SAFE)
if __name__ == "__main__":
    multiprocessing.freeze_support()  # IMPORTANT for Windows

    p1 = multiprocessing.Process(target=startJarvis)
    p2 = multiprocessing.Process(target=listenHotword)

    p1.start()
    p2.start()

    p1.join()

    if p2.is_alive():
        p2.terminate()
        p2.join()

    print("System stopped")
