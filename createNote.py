import curses
import json
import os

from curses.textpad import Textbox, rectangle
from datetime import datetime
#############################################################
#
# TODO:
# 
#############################################################
def createNote()-> dict:
    tmp_dict = {}
    date_dict = {}
    place_note = {}
    final_dict = {}
    tmp_name = ""
    win = curses.newwin(curses.LINES,curses.COLS,0,0)
    rectangle(win,0,0,int(curses.LINES-3),int(curses.COLS - 3))
    win.addstr(0,0, "Notes:")
    curses.echo()
    win.addstr(1,1, "Name: ")
    tmp_name = win.getstr().decode('utf-8')
    win.addstr(2,1, "Date: ")
    date_time = datetime.now()
    date = date_time.strftime("%Y-%m-%d %H:%M:%S")
    win.addstr(date)
    win.refresh()
    win.addstr(3,1, "Note: ")
    place_note['note'] = win.getstr().decode('utf-8')
    tmp_dict.update(place_note)
    date_dict[date] = tmp_dict
    final_dict['name'] = tmp_name
    final_dict['entry'] = date_dict
    curses.noecho()
    return final_dict
