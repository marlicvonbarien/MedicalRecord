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
    win.addstr(3,1, "Note: ")
    note_dict['Note'] = win.getstr().decode('utf-8')
    win.addstr(int(curses.LINES - 4),int((curses.COLS / 2) - 3), "Author Name: ")
    note_dict['Author'] = win.getstr().decode('utf-8')
    curses.noecho()
    saveNotes(note_dict,note_dict['Author'])
    writeLog("Note successfully saved")
    return note_dict
