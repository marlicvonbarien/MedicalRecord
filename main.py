import curses
from curses import wrapper
from curses.textpad import Textbox, rectangle
from saveVitals import saveVitals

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
    return vitals

def main(stdscr):
    stdscr.clear()
    vitals = {}

    while True:
        stdscr.move(int(curses.LINES / 2), int((curses.COLS / 2) - 3))
        stdscr.addstr("Welcome")
        stdscr.move(int((curses.LINES / 2) + 1), int((curses.COLS / 2) - 8))
        stdscr.addstr("V - Enter Vitals")
        stdscr.move(int((curses.LINES / 2) + 2), int((curses.COLS / 2) - 4))
        stdscr.addstr("Q - Quit")
        stdscr.refresh()
        choice = stdscr.getkey()
        if choice == 'q':
            break
        if choice == 'v':
            vitals = getVitals()
            stdscr.move(int((curses.LINES / 2) + 3), int((curses.COLS / 2) - 8))
            stdscr.addstr("S - Save Vitals")
            stdscr.refresh()
            choice = stdscr.getkey()
            if choice == 's':
                saveVitals(vitals)
            else:
                stdscr.clear()

wrapper(main)
