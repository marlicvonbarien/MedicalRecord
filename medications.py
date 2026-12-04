import curses
from curses.textpad import Textbox, rectangle

#############################################################
#
# TODO:
#   -Get list of medications - done
#   -Save medications - done
#   -Store medications - done
# 
#############################################################
def medications(screen):  
    pass

def getMedications(medications: dict | None):
    medications = {}
    tmp_dict = {}
    tmp_name = ""
    win = curses.newwin(curses.LINES,curses.COLS,0,0)
    rectangle(win,0,0,int(curses.LINES-3),int(curses.COLS - 3))
    win.addstr(0,0, "Enter Medication List:")
    win.addstr(1,1, "Medication Name: ")
    curses.echo()
    tmp_name = win.getstr(1,20,50).decode('utf-8')
    if tmp_name == 'q':
        win.erase()
        win.refresh()
        return 0
    win.addstr(2,1, "Dosage: ")
    tmp_dict["dosage"] = win.getstr(2, 20, 50).decode('utf-8')
    if tmp_dict["dosage"] == 'q':
        win.erase()
        win.refresh()
        return 0
    win.addstr(3,1, "Frequency: ")
    tmp_dict["frequency"] = win.getstr(3,20,50).decode('utf-8')
    if tmp_dict["frequency"] == 'q':
        win.erase()
        win.refresh()
        return 0
    win.addstr(4,1, "Route: ")
    tmp_dict["route"] = win.getstr(4,20,50).decode('utf-8')
    if tmp_dict["route"] == 'q':
        win.erase()
        win.refresh()
        return 0
    win.addstr(5,1, "Location: ")
    tmp_dict["location"] = win.getstr(5,20,50).decode('utf-8')
    if tmp_dict["location"] == 'q':
        win.erase()
        win.refresh()
        return 0
    curses.noecho()
    win.erase()
    win.refresh()
    medications[tmp_name] = tmp_dict
    return medications


