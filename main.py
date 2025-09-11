from player import Player
import os
import time
from tkinter import *

playersDict = {}
playersLogged = []
admin_key = []
path_key = []
pos = []

def starting_input():
    print()

    admin_key.append(admin_var.get())
    path_key.append(path_var.get().replace("\\", '/'))

    print(admin_key[0])
    print(path_key[0])

    root.destroy()


def open_latest(path):
    running = False
    os.chdir(path)
    log = open("latest.log", 'r')

    # skip the intro lines
    #for i in range(356):
    #    log.readline()

    return log


def check_line(line, admin):
    if line[:7] == "[CHAT] " and line[7:8] != "<":
        if line[-6:-1] == "match" or line[-7:-2] == "match" or line[-6:-2] == "mute":
            #print("Match status update")
            return False
        elif "blinded" in line:
            #print("blinded")
            return False
        elif admin in line or "Gamerule" in line:
            print("organizer")
            return False
        else:
            return True
    elif line[:7] == "[CHAT] " and line[7:8] == "<":
        #print(line)
        return False
    else:
        return False

def get_player_name(line):
    name = line.split(" ", 1)
    return name[0]

def new_player_check(name):
    if name not in playersLogged:
        playersDict[name] = Player(name)
        playersLogged.append(name)

def print_players():
    for player in playersLogged:
        current = playersDict[player]
        print(current.get_name() + ":", current.get_score())

def reset_players():
    for player in playersLogged:
        playersDict[player].new_match()

def get_advancement_name(line):
    advancement = line.split("[", 1)
    adv = advancement[1].replace(" ", "_")
    adv = adv.replace(",", '')
    adv = adv.replace('"', '')
    adv = adv.replace("'", "")
    return adv[:-2]

def score_advancement(name, adv):
    player = playersDict[name]
    player.get_advancement(adv)

def scores_to_string():
    scores = ""
    for player in playersLogged:
        current = playersDict[player]
        scores = scores + current.get_name() + ": " + str(current.get_score()) +"\n"

    return scores

#def clear_text():
    #score_display.delete("1.0", "end")

def score_update_loop():
    #clear_text()

    run_game(admin_key[0], path_key[0])
    string_scores = scores_to_string()
    score_text.insert(END, string_scores)
    score_display.update()
    print("-----------------------------------------------------------")
    print()
    print()
    time.sleep(59)
    score_display.after(1000, score_update_loop())

def run_game(admin, path):
    print("looped")
    running = True
    log = open_latest(path)
    # check scores while running
    while running:
        next = log.readline()
        pos[0] += 1
        #print("reading line", linecount)

        #check if file ended
        if next == "":
            running = False

        #handle the next line
        line = next[33:]
        if check_line(line, admin):
            trimmed_line = line[7:]
            name = get_player_name(trimmed_line)
            adv = get_advancement_name(trimmed_line)
            new_player_check(name)
            score_advancement(name, adv)
            print(name, "got", adv, "Total Score:", playersDict[name].get_score())

        #for testing in log files
        if "[CHAT] You can chat with other players in the same match." in line:
            print("NEW GAME")
            reset_players()
    log.close()

#setup
print("Launching Scuffed%......")
pos.append(0)
running = True

#Launch the Window
root = Tk()
head = Label(root, text="Scuffed% Scoring Window")

admin_var = StringVar()
path_var = StringVar()

#name_entry = tk.Entry(root,textvariable = name_var, font=('calibre',10,'normal'))
#passw_entry=tk.Entry(root, textvariable = passw_var, font = ('calibre',10,'normal'), show = '*')
admin_prompt = Label(root, text="Admin MC Username").grid(row = 1)
admin_entry = Entry(root, textvariable=admin_var).grid(row = 1, column = 1)

path_prompt = Label(root, text="Path to log file").grid(row = 2)
path_entry = Entry(root, textvariable=path_var).grid(row = 2, column = 1)

submit_button=Button(root,text = 'Submit', command = starting_input).grid(row = 3, column = 1)
root.mainloop()

#running match
score_display = Tk()
score_display.title("Scuffed% Scoring Window")
score_display.geometry("200x200")

score_text = Text(score_display)
score_text.pack()

score_display.after(100, run_game(admin_key[0], path_key[0]))
string_scores = scores_to_string()
score_text.insert(END, string_scores)
score_display.update()

score_display.after(1000, score_update_loop())

score_display.mainloop()




#TESTING CODE
#log = open_latest()
#string = log.readline()
#trimmed = string[33:]
#print(trimmed)
#if check_line(trimmed):
#    print("passed")
#trimmed_line = trimmed[7:]
#print(trimmed_line)
#name = get_player_name(trimmed_line)
#print(name)
#adv = get_advancement_name(trimmed_line)
#print(adv)
#Testing Code Over




