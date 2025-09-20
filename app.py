import tkinter as tk
from playsound import playsound
import threading

class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("My App")
        self.geometry("400x400")
        self.interface()

    def interface(self):
        label = tk.Label(self, text="Aplikasi Alarm", font=("Arial", 20))
        label.grid(row=0, column=0, sticky="nsew",columnspan=2)

        button = tk.Button(self, text="Alarm")
        button.grid(row=1, column=0, sticky="nsew")

        button = tk.Button(self, text="Buzzer", command=self.playBuzzer)
        button.grid(row=1, column=1, sticky="nsew")


    def playBuzzer(self):
        thread = threading.Thread(target=playsound, args=("buzzer.wav",))
        thread.start()

    def playAlarm(self):
        thread = threading.Thread(target=playsound, args=("alarm.wav",))
        thread.start()

if __name__ == "__main__":
    app = App()
    app.mainloop()

