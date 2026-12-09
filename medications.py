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

def getMedications(medications: dict | None,name):
    if not medications:
        medications = {}
    medications.update(medications)
    tmp_dict = {}
    tmp_dict2 = {}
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
    tmp_dict["Dosage"] = win.getstr(2, 20, 50).decode('utf-8')
    if tmp_dict["Dosage"] == 'q':
        win.erase()
        win.refresh()
        return 0
    win.addstr(3,1, "Frequency: ")
    tmp_dict["Frequency"] = win.getstr(3,20,50).decode('utf-8')
    if tmp_dict["Frequency"] == 'q':
        win.erase()
        win.refresh()
        return 0
    win.addstr(4,1, "Route: ")
    tmp_dict["Route"] = win.getstr(4,20,50).decode('utf-8')
    if tmp_dict["Route"] == 'q':
        win.erase()
        win.refresh()
        return 0
    win.addstr(5,1, "Location: ")
    tmp_dict["Location"] = win.getstr(5,20,50).decode('utf-8')
    if tmp_dict["Location"] == 'q':
        win.erase()
        win.refresh()
        return 0
    win.addstr(6,1, "Reason: ")
    tmp_dict["Reason"] = win.getstr(6,20,50).decode('utf-8')
    if tmp_dict["Reason"] == 'q':
        win.erase()
        win.refresh()
        return 0
    curses.noecho()
    win.erase()
    win.refresh()
    tmp_dict2[tmp_name] = tmp_dict
    medications.update(tmp_dict2)
    return medications
