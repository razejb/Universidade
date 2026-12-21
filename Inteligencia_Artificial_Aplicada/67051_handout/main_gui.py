# main_gui.py
# Interface do jogo

import tkinter as tk
from tkinter import ttk, messagebox

from game_state import GameState


class App(tk.Tk):
    def __init__(self, m=5, n=5):
        tk.Tk.__init__(self)
        self.title("Artifact Hunt")

        self.m = m
        self.n = n
        self.gs = GameState(self.m, self.n)

        self.mode = tk.StringVar()
        self.mode.set("SURVEY")

        self.sensor = tk.StringVar()
        self.sensor.set("GPR")

        self.show_debug = tk.BooleanVar()
        self.show_debug.set(False)

        self._build_ui()
        self._refresh()
        self._update_history()

    def _build_ui(self):
        # -------- Top bar --------
        top = ttk.Frame(self, padding=10)
        top.grid(row=0, column=0, sticky="ew")

        ttk.Label(top, text="Mode:").grid(row=0, column=0, sticky="w")
        ttk.Radiobutton(top, text="Survey", variable=self.mode, value="SURVEY", command=self._refresh).grid(row=0, column=1)
        ttk.Radiobutton(top, text="Excavate", variable=self.mode, value="EXCAVATE", command=self._refresh).grid(row=0, column=2)

        ttk.Label(top, text="Sensor:").grid(row=0, column=3, padx=(10, 0))
        self.sensor_cb = ttk.Combobox(top, textvariable=self.sensor, values=["GPR", "MAG", "VIS"], width=10, state="readonly")
        self.sensor_cb.grid(row=0, column=4)

        self.budget_lbl = ttk.Label(top, text="")
        self.budget_lbl.grid(row=0, column=5, padx=(10, 0))

        self.last_lbl = ttk.Label(top, text="")
        self.last_lbl.grid(row=0, column=6, padx=(10, 0))

        ttk.Checkbutton(top, text="Debug (show artifact)", variable=self.show_debug, command=self._refresh).grid(row=0, column=7, padx=(10, 0))
        ttk.Button(top, text="New Game", command=self._new_game).grid(row=0, column=8, padx=(10, 0))

        # -------- Grid --------
        grid = ttk.Frame(self, padding=10)
        grid.grid(row=1, column=0)

        self.buttons = []
        for i in range(self.m):
            row_btns = []
            for j in range(self.n):
                b = ttk.Button(grid, text="", width=11)
                b.grid(row=i, column=j, padx=2, pady=2)
                b.config(command=lambda ii=i, jj=j: self._cell_click(ii, jj))
                row_btns.append(b)
            self.buttons.append(row_btns)

        # -------- History --------
        hist = ttk.Frame(self, padding=10)
        hist.grid(row=2, column=0, sticky="ew")

        ttk.Label(hist, text="History:").grid(row=0, column=0, sticky="w")

        self.history_list = tk.Listbox(hist, height=6, width=120)
        self.history_list.grid(row=1, column=0, sticky="ew")

        # Listbox na horizontal
        hist.columnconfigure(0, weight=1)
        self.columnconfigure(0, weight=1)

    def _update_history(self):
        self.history_list.delete(0, tk.END)
        for line in self.gs.history:
            self.history_list.insert(tk.END, line)

    def _new_game(self):
        self.gs = GameState(self.m, self.n)
        self.last_lbl.config(text="")
        self._refresh()
        self._update_history()

    def _cell_click(self, i, j):
        try:
            if self.mode.get() == "SURVEY":
                reading = self.gs.survey(self.sensor.get(), i, j)

                self.gs  
                self.last_lbl.config(text="Last: " + self.sensor.get() + "(" + str(i) + "," + str(j) + ")=" + str(reading))

            else:
                score = self.gs.excavate(i, j)

                ar = self.gs.artifact[0]
                ac = self.gs.artifact[1]

                if score > 0:
                    messagebox.showinfo("Result", "Hit! Score=" + str(score) + "\nArtifact at (" + str(ar) + "," + str(ac) + ")")
                else:
                    messagebox.showinfo("Result", "Miss. Score=0\nArtifact at (" + str(ar) + "," + str(ac) + ")")

                self.last_lbl.config(text="Last: EXCAVATE(" + str(i) + "," + str(j) + ") score=" + str(score))

        except Exception as e:
            messagebox.showerror("Error", str(e))

        self._refresh()
        self._update_history()

    def _refresh(self):
        self.budget_lbl.config(text="Budget: " + str(self.gs.budget))

        for i in range(self.m):
            for j in range(self.n):
                p = self.gs.posterior[i][j]
                txt = "{:5.1f}%\n({},{})".format(p * 100, i, j)

                if self.show_debug.get() and (i, j) == self.gs.artifact:
                    txt = txt + "\nA"

                self.buttons[i][j].config(text=txt)

        if self.gs.game_over:
            self.sensor_cb.config(state="disabled")
        else:
            self.sensor_cb.config(state="readonly")


def main():
    app = App(m=5, n=5)
    app.mainloop()


if __name__ == "__main__":
    main()
