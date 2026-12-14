"""11И. Сохраните свою копию. Запускать в Python 3 с Tkinter."""
import tkinter as tk
from tkinter import ttk

times = ("14:00", "15:00", "16:00", "17:00")
bookings = {}  # ключ — время, значение — название группы


def reserve(slot, group):
    group = group.strip()
    if status(slot) == "Свободно":
        bookings[slot] = group
        return "Готово"
    return f"Занято, {status(slot)}"


def status(slot):
    if slot in bookings:
        return bookings[slot]
    return "Свободно"


def refresh():
    rows = [f"{slot}     {status(slot)}" for slot in times]
    schedule.config(text="\n".join(rows))


def on_click():
    result = reserve(choice.get(), entry.get())
    message.config(text=result)
    refresh()


def main():
    global choice, entry, message, schedule
    root = tk.Tk()
    root.title("Школьная лаборатория")
    panel = ttk.Frame(root, padding=22)
    panel.pack(fill="both", expand=True)
    ttk.Label(panel, text="Бронь на сегодня", font=("Arial", 17, "bold")).pack(anchor="w")
    ttk.Label(panel, text="Группа (вымышленное название)").pack(anchor="w", pady=(14, 3))
    entry = ttk.Entry(panel, width=34)
    entry.pack(fill="x")
    ttk.Label(panel, text="Начало сеанса").pack(anchor="w", pady=(12, 3))
    choice = ttk.Combobox(panel, values=times, state="readonly")
    choice.current(0)
    choice.pack(fill="x")
    ttk.Button(panel, text="Забронировать", command=on_click).pack(fill="x", pady=12)
    message = ttk.Label(panel, text="Выберите время", wraplength=310)
    message.pack(anchor="w")
    schedule = ttk.Label(panel, justify="left", wraplength=310, font=("Arial", 13))
    schedule.pack(anchor="w", pady=(16, 0))
    refresh()
    root.mainloop()


if __name__ == "__main__":
    main()







