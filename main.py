from createNote import createNote
from curses import wrapper
from curses.textpad import Textbox, rectangle
from dotenv import load_dotenv
from medications import getMedications
from recallMedications import recallMedications
from recallNote import recallNote
from recallVitals import recallVitals
from saveMedications import saveMedications
from saveVitals import saveVitals
from datetime import datetime
from writeLog import writeLog

import sys
import curses
import mariadb
import os

if getattr(sys, 'frozen', False):
    base_path = sys._MEIPASS
else:
    base_path = os.path.dirname(os.path.abspath(__file__))

env_path = os.path.join(base_path, '.env')

load_dotenv(dotenv_path=env_path)

def getVitals(name: str):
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

def welcome(stdscr, name =""):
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
    stdscr.move(int((curses.LINES / 2) + 2), int((curses.COLS / 2) - 8))
    stdscr.addstr("N - Create Notes")
    stdscr.move(int((curses.LINES / 2) + 3), int((curses.COLS / 2) - 8))
    stdscr.addstr("F - Read Notes")
    stdscr.move(int((curses.LINES / 2) + 4), int((curses.COLS / 2) - 4))
    stdscr.addstr("Q - Quit")
    if not name:
        stdscr.addstr(1,1,"Please Enter a patient name: ")
        curses.echo()
        name = stdscr.getstr().decode('utf-8')
    stdscr.refresh()
    curses.noecho()
    return name

def main(stdscr):
    stdscr.clear()
    vitals = {}

    try:
        conn = mariadb.connect(
                host=os.getenv("DB_HOST"),
                port=int(os.getenv("DB_PORT", 3306)),
                user=os.getenv("DB_USER"),
                password=os.getenv("DB_PASSWORD"),
                database=os.getenv("DB_NAME")
                )
        writeLog(f"Connected to MariaDB successfully!")
        #The following is an example of how to do a SQL 
        #query for mariadb
        cursor = conn.cursor()
        cursor.execute("SELECT VERSION()")
        connected = f"Mariadb Version: {cursor.fetchone()[0]}"
        writeLog(connected)
    except mariadb.Error as e:
        writeLog(f"Error connecting to MariaDB: {e}\n")
    finally:
        if 'conn' in locals() and conn:
            conn.close()

    first_greeting = True
    while True:
        if first_greeting:
            name = welcome(stdscr)
            first_greeting = False
        if not first_greeting:
            name = welcome(stdscr, name)
        curses.noecho()
        curses.curs_set(0)
        if not name:
            stdscr.addstr("No really, I need to know who to look up.")
        choice = stdscr.getkey()
        if choice == 'q':
            break
        if choice == 'v':
            vitals = getVitals(name)
            stdscr.clear()
            stdscr.move(int((curses.LINES / 2)), int((curses.COLS / 2) - 8))
            stdscr.addstr("S - Save Vitals")
            stdscr.move(int((curses.LINES / 2) + 1), int((curses.COLS / 2) - 8))
            stdscr.addstr("Press any key to return")
            stdscr.refresh()
            choice = stdscr.getkey()
            if choice == 's':
                saveVitals(vitals,name)
            else:
                stdscr.clear()
        if choice == 'm':
            medications = {}
            while True:
                medications.update(getMedications(medications,name))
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
                    saveMedications(medications, name)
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
            stdscr.addstr(1,1,f"{note['Patient']}: \n")
            for notes,index in note.items():
                stdscr.addstr(f"\t{notes}: {index}\n")
            stdscr.getkey()
        if choice == 'r':
            vitals = dict(sorted(recallVitals(name).items(), reverse=True))
            stdscr.clear()
            stdscr.move(0,0)
            key_list = list(vitals.keys())
            if len(key_list) > 2:
                tmp_vitals = {}
                for index in range (0, 3):
                    tmp_vitals[key_list[index]] = vitals[key_list[index]]
            else:
                tmp_vitals = vitals
            for date,vital in tmp_vitals.items():
                stdscr.addstr(f"Date: {date}\n")
                for key, value in vital.items():
                    tmp_string = f"\t{key}: {value}\n"
                    stdscr.addstr(tmp_string)
            stdscr.refresh()
            stdscr.getkey()
        if choice == 'e':
            win = curses.newwin(curses.LINES,curses.COLS,0,0)
            rectangle(win,0,0,int(curses.LINES-3),int(curses.COLS-3))
            win.addstr(0,0,"Medication List:")
            win.refresh()
            medications = dict(sorted(recallMedications(name).items(), reverse=True))
            key_list = list(medications.keys())
            if len(key_list) >= 2:
                tmp_dict = medications[key_list[0]]
                tmp2_dict = medications[key_list[1]]
                stdscr.clear()
                win = curses.newwin(int(curses.LINES),int(curses.COLS),0,0)
                rectangle(win,0,0,int(curses.LINES-3),int(curses.COLS-3))
                win.addstr(0,int(curses.COLS/2)-6,"Medications:")
#                win.addstr(f"Date: {key_list[0]}\n")
                win2 = curses.newwin(int(curses.LINES-9),int(curses.COLS-9),1,1)
                win2.addstr(0,0,f"Date: {key_list[0]}\n")
                win.refresh()
                for date,medication in tmp_dict.items():
                    tmp_date = f"\tMedication:\n\t\t {date}:\n"
                    win2.addstr(tmp_date)
                    for key, value in medication.items():
                        tmp_string = f"\t\t\t{key}: {value}\n"
                        win2.addstr(tmp_string) 
                win2.refresh()
                win2.addstr(f"Date: {key_list[1]}\n")
                for date,medication in tmp2_dict.items():
                    tmp_date = f"\tMedication:\n\t\t {date}:\n"
                    win2.addstr(tmp_date)
                    for key, value in medication.items():
                        tmp_string = f"\t\t\t{key}: {value}\n"
                        win2.addstr(tmp_string) 
                win2.refresh()
            else:
                stdscr.clear()
                win = curses.newwin(int(curses.LINES),int(curses.COLS),0,0)
                rectangle(win,0,0,int(curses.LINES-3),int(curses.COLS-3))
                win.addstr(1,1,f"Date: {key_list[0]}\n")
                for date, medication in medications[key_list[0]].items():
                    tmp_date = f"\tMedicatoin:\n\t\t {date}\n"
                    win.addstr(tmp_date)
                    for key,value in medication.items():
                        tmp_string = f"\t\t\t{key}: {value}\n" 
                        win.addstr(tmp_string)
            win.refresh()
            win.getkey()
        if choice =='f':
            stdscr.clear()
            stdscr.refresh()
            rectangle(stdscr,0,0,int(curses.LINES-2),int(curses.COLS-1))
            stdscr.addstr(0,int(curses.COLS/2)-5,f"Notes: {name}")
            stdscr.refresh()
            pad = curses.newpad(int(curses.LINES-2),int(curses.COLS-2))
            pad.refresh(1,1,1,1,int(curses.LINES-2),int(curses.COLS-2))
            curses.echo()
            notes = dict(sorted(recallNote(name).items(),reverse=True))
            if not notes:
                pad.addstr(f"No such record as {name}")
                pad.refresh(1,1,1,1,int(curses.LINES-3),int(curses.COLS-3))
                pad.getch()
                curses.noecho()
                continue
            keys_list = list(notes.keys())
            pad.addstr(1,1,f"Patient: {notes[keys_list[0]]['Patient']}\n") 
            count = 0
            for date in keys_list:
                pad.addstr(f"\tDate: {date}\n")
                pad.addstr(f"\t\tNote: {notes[keys_list[count]]['Note']}\n")
                pad.addstr(f"\t\t\tAuthor: {notes[keys_list[count]]['Author']}\n")
                count += 1
            pad.addstr(f"\t\tPress any key to return to main menu")
            pad.refresh(0,0,1,1,int(curses.LINES-3),int(curses.COLS-3))
            curses.noecho()
            stdscr.getch()
wrapper(main)
