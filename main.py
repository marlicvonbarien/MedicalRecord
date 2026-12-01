import curses
from curses import wrapper
from curses.textpad import Textbox, rectangle

def vitals():
    win = curses.newwin(6,45,0,0)
    rectangle(win,0,0,5,43)
    win.addstr(0,0, "Enter Vitals:")
    win.addstr(1,1, "Temp: ")
    curses.echo()
    win.getstr(1,9,5)
    win.addstr(2,1, "Bp: ")
    win.getstr(2,9,5)
    win.addstr(3,1, "Pulse: ")
    win.getstr(3,9,5)
    win.addstr(4,1, "Resp: ")
    win.getstr(4,9,5)
    curses.noecho()
    win.refresh()

def main(stdscr):
    stdscr.clear()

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
            vitals()

wrapper(main)
