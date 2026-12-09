import curses
import json
import os

from writeLog import writeLog
from curses.textpad import Textbox, rectangle
from datetime import datetime
from saveNote import saveNotes
#############################################################
#
# TODO:
# 
#############################################################
def createNote()-> dict:
    note_dict = {}
    win = curses.newwin(curses.LINES,curses.COLS,0,0)
    rectangle(win,0,0,int(curses.LINES-3),int(curses.COLS - 3))
    win.addstr(0,0, "Notes:")
    curses.echo()
    win.addstr(1,1, "Name: ")
    note_dict['Patient'] = win.getstr().decode('utf-8')
    curses.noecho()
    border = rectangle(win,3,1,33,63)
    win.addstr(3,1,"Note: ")
    win.refresh()
    edit_win = curses.newwin(20,60,5,2)
    pad = Textbox(edit_win, insert_mode=True)
    pad.edit()
    note_dict['Note'] = pad.gather()
    curses.echo()
    win.addstr(int(curses.LINES - 4),int((curses.COLS / 2) - 3), "Author Name: ")
    note_dict['Author'] = win.getstr().decode('utf-8')
    curses.noecho()
    saveNotes(note_dict,note_dict['Author'])
    writeLog("Note successfully saved")
    return note_dict
