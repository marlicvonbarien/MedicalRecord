from createNote import createNote
from curses import wrapper
from curses.textpad import Textbox, rectangle
from medications import getMedications
from recallMedications import recallMedications
from recallVitals import recallVitals
from saveMedications import saveMedications
from saveVitals import saveVitals

import curses

def getVitals():
    vitals = {}
    win = curses.newwin(6,45,0,0)
    rectangle(win,0,0,5,43)
    win.addstr(0,0, "Enter Vitals:")
    win.addstr(1,1, "Temp: ")
    curses.echo()
    vitals["Temp"] = win.getstr(1,9,5).decode('utf-8')
    if vitals["Temp"] == 'q':
        win.erase()
        win.refresh()
        return 0
    win.addstr(2,1, "Bp: ")
    vitals["sys"] = win.getstr(2, 9, 5).decode('utf-8')
    if vitals["sys"] == 'q':
        win.erase()
        win.refresh()
        return 0
    win.addstr(2,13, "/")
    vitals["dia"] = win.getstr(2,15,5).decode('utf-8')
    if vitals["dia"] == 'q':
        win.erase()
        win.refresh()
        return 0
    win.addstr(3,1, "Pulse: ")
    vitals["pulse"] = win.getstr(3,9,5).decode('utf-8')
    if vitals["pulse"] == 'q':
        win.erase()
        win.refresh()
        return 0
    win.addstr(4,1, "Resp: ")
    vitals["resp"] = win.getstr(4,9,5).decode('utf-8')
    if vitals["resp"] == 'q':
        win.erase()
        win.refresh()
        return 0
    curses.noecho()
    win.erase()
    win.refresh()
    del win
    return vitals

def welcome(stdscr):
    stdscr.clear()
    rectangle(stdscr,0,0,curses.LINES-2,curses.COLS-2)
    stdscr.move(int((curses.LINES / 2) - 3), int((curses.COLS / 2) - 3))
    stdscr.addstr("Welcome")
    stdscr.move(int((curses.LINES / 2) - 2), int((curses.COLS / 2) - 8))
    stdscr.addstr("V - Enter Vitals")
    stdscr.move(int((curses.LINES / 2) - 1), int((curses.COLS / 2) - 8))
    stdscr.addstr("R - Recall Vitals")
    stdscr.move(int((curses.LINES / 2) + 0), int((curses.COLS / 2) - 8))
    stdscr.addstr("M - Medications")
    stdscr.move(int((curses.LINES / 2) + 1), int((curses.COLS / 2) - 8))
    stdscr.addstr("E - Show Medication List")
    stdscr.move(int((curses.LINES / 2) + 2), int((curses.COLS / 2) - 7))
    stdscr.addstr("N - Show Notes")
    stdscr.move(int((curses.LINES / 2) + 3), int((curses.COLS / 2) - 4))
    stdscr.addstr("Q - Quit")
    stdscr.refresh()

def main(stdscr):
    stdscr.clear()
    vitals = {}

    while True:
        welcome(stdscr)
        choice = stdscr.getkey()
        if choice == 'q':
            break
        if choice == 'v':
            vitals = getVitals()
            stdscr.clear()
            stdscr.move(int((curses.LINES / 2)), int((curses.COLS / 2) - 8))
            stdscr.addstr("S - Save Vitals")
            stdscr.move(int((curses.LINES / 2) + 1), int((curses.COLS / 2) - 8))
            stdscr.addstr("Press any key to return")
            stdscr.refresh()
            choice = stdscr.getkey()
            if choice == 's':
                saveVitals(vitals)
            else:
                stdscr.clear()
        if choice == 'm':
            medications = {}
            while True:
                medications.update(getMedications(medications))
                stdscr.clear()
                stdscr.move(0,0)
                for meds,medication in medications.items():
                    tmp_name = f"Medication: {meds}\n"
                    stdscr.addstr(tmp_name)
                    for key, value in medication.items():
                        tmp_string = f"\t{key}: {value}\n"
                        stdscr.addstr(tmp_string)
                stdscr.move(int((curses.LINES / 2)-1), int((curses.COLS / 2) - 8))
                stdscr.addstr("M - Add Medications")
                stdscr.move(int((curses.LINES / 2)), int((curses.COLS / 2) - 8))
                stdscr.addstr("S - Save Medications")
                stdscr.move(int((curses.LINES / 2) + 1), int((curses.COLS / 2) - 8))
                stdscr.addstr("Press 'Q' to return")
                stdscr.refresh()
                choice = stdscr.getkey()
                if choice == 's':
                    message = saveMedications(medications)
                    stdscr.move(0,0)
                    stdscr.addstr(message)
                    stdscr.refresh()
                    stdscr.getkey()
                    break
                elif choice == 'q':
                    stdscr.clear()
                    break
                else:
                    stdscr.clear()
        if choice == 'n':
            note = createNote()
            stdscr.clear()
            stdscr.addstr(1,1,f"{note['name']}: \n")
            for notes,index in note['entry'].items():
                stdscr.addstr(f"\tDate: {notes}\n")
                for key,value in index.items():
                    tmp2_string = f"\t\tNote: {value}\n"
                    stdscr.addstr(tmp2_string)
            stdscr.getkey()
        if choice == 'r':
            vitals = dict(sorted(recallVitals().items(), reverse=True))
            stdscr.clear()
            stdscr.move(0,0)
            if len(vitals) > 7:
                tmp_vitals = vitals[0]
                for i in range(1, 7):
                    tmp_vitals[i] = vitals[i]
            else:
                tmp_vitals = vitals
            for date,vital in tmp_vitals.items():
                tmp_date = f"Date: {date}\n"
                stdscr.addstr(tmp_date)
                for key, value in vital.items():
                    tmp_string = f"\t{key}: {value}\n"
                    stdscr.addstr(tmp_string)
            stdscr.refresh
            stdscr.getkey()
        if choice == 'e':
            medications = dict(sorted(recallMedications().items(), reverse=True))
            if len(medications) > 2:
                tmp_dict = medications[0]
                tmp_dict.append(medications[1])
            else:
                tmp_dict = medications
            stdscr.clear()
            stdscr.move(0,0)
            for date,medication in tmp_dict.items():
                tmp_date = f"Date: {date}:\n"
                stdscr.addstr(tmp_date)
                for key, value in medication.items():
                    tmp_string = f"\t{key}:\n"
                    stdscr.addstr(tmp_string)
                    for item, result in value.items():
                        tmp2_string = f"\t\t{item}: {result}\n"
                        stdscr.addstr(tmp2_string)
            stdscr.refresh
            stdscr.getkey()

wrapper(main)
