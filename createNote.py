import curses
import json
import os

from curses.textpad import Textbox, rectangle
from datetime import datetime
#############################################################
#
# TODO:
#   - Add a space for a patient name
#   - Add a space for a time stamp
#   - Add a space for a written by (author)
# 
#############################################################
def createNote()-> dict:
    tmp_dict = {}
    tmp_name = ""
    win = curses.newwin(curses.LINES,curses.COLS,0,0)
    rectangle(win,0,0,int(curses.LINES-3),int(curses.COLS - 3))
    win.addstr(0,0, "Notes:")
    curses.echo()
    win.addstr(1,1, "Name: ")
    tmp_name = win.getstr()
    win.addstr(2,1, "Date: ")
    date_time = datetime.now()
    date = date_time.strftime("%Y-%m-%d %H:%M:%S")
    tmp_dict['date'] = date
    win.addstr(date)
    win.getstr()
    win.addstr(3,1, "Note: ")
    tmp_dict['note'] = win.getstr()
    curses.noecho()
    return 0
