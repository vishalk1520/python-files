import tkinter as tk
import time

class Stopwatch(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Stopwatch")
        self.geometry("300x300")

        self.start_time = None
        self.running = False
        self.elapsed_time = 0

        self.display = tk.Label(self, text="00:00:00", font=("Helvetica", 30))
        self.display.pack(pady=20)

        self.start_button = tk.Button(self, text="Start", width=10, command=self.start)
        self.start_button.pack(side="left", padx=10)

        self.stop_button = tk.Button(self, text="Stop", width=10, command=self.stop)
        self.stop_button.pack(side="left", padx=10)

        self.reset_button = tk.Button(self, text="Reset", width=10, command=self.reset)
        self.reset_button.pack(side="left", padx=10)

        self.update_clock()

    def start(self):
        if not self.running:
            self.start_time = time.time() - self.elapsed_time
            self.running = True
            self.update_clock()

    def stop(self):
        if self.running:
            self.elapsed_time = time.time() - self.start_time
            self.running = False

    def reset(self):
        self.elapsed_time = 0
        if self.running:
            self.start_time = time.time()
        self.update_display()

    def update_clock(self):
        if self.running:
            self.elapsed_time = time.time() - self.start_time
            self.after(10, self.update_clock)
        self.update_display()

    def update_display(self):
        minutes, seconds = divmod(int(self.elapsed_time), 60)
        hours, minutes = divmod(minutes, 60)
        self.display.config(text=f"{hours:02}:{minutes:02}:{seconds:02}")

if __name__ == "__main__":
    app = Stopwatch()
    app.mainloop()
