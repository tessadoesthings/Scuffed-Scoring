from player import Player
import keyboard
import os
import time
from tkinter import *

playersDict = {}
playersLogged = []
admin_key = []
path_key = []


def starting_input():
    print()

    admin_key.append(admin_var.get())
    path_key.append(path_var.get().replace("\\", '/'))
    path_key.append(out_var.get().replace("\\", '/'))
    filename = file_var.get() + ".txt"
    path_key.append(filename)

    #print(admin_key[0])
    #print(path_key[0])

    close_root()

def close_root():
    root.destroy()

def close_ending(ending):
    ending.destroy()

def open_latest(path):
    os.chdir(path)
    log = open("latest.log", 'r')

    # skip the intro lines
    #for i in range(356):
    #    log.readline()

    return log

def create_scores(path, filename):
    os.chdir(path)
    new_output_file = f"{filename}"
    output = open(new_output_file, 'w')
    return output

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
    elif playersDict[name].get_status() == "Offline":
            playersDict[name].set_status("Playing")

def print_players():
    for player in playersLogged:
        current = playersDict[player]
        print(current.get_name() + ":", current.get_score())

def get_players_bests():
    scores = ""
    for player in playersLogged:
       scores = scores + str(playersDict[player].get_best_score()) + "\n"
    return scores

def write_scores(loggedcount):
    loggedcount += 1
    print(loggedcount)
    os.chdir(path_key[1])
    with open(f"{path_key[2]}", 'w') as output:
        output.write("Last Updated in Minute "+ str(loggedcount) + ":\n")
        for player in playersLogged:
            current = playersDict[player]
            if current.get_status() == "Playing":
                string = current.get_name() + ": " + str(current.get_score()) + "\n"
                output.write(string)
        output.write("------------------------------------\n")
        output.flush()
    print("logged")
    return loggedcount

def write_best_scores():
    os.chdir(path_key[1])
    with open(f"{path_key[2]}", 'w') as output:
        print("ending file path opened...")
        output.write("Players Current Best Scores:\n")
        for player in playersLogged:
            current = playersDict[player]
            string = current.get_name() + ": " + str(current.get_best_score()) + "\n"
            output.write(string)
        output.write("------------------------------------\n")
        output.flush()
    print("best scores logged")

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

def run_match(admin, log, minute, linecount, loggedcount):
    linecount = check_logs(admin, log, linecount)
    print_players()
    loggedcount = write_scores(loggedcount)
    time.sleep(60)
    new_minute = minute + 1
    print("minute: " + str(new_minute))

    if new_minute <= 2:
        run_match(admin, log, new_minute, linecount, loggedcount)
    else:
        print("to ending")
        log.close()
        end_match()

def check_logs(admin, log, linecount):
    print("checking logs:", linecount)
    hasLine = True
    # check scores while running
    while hasLine:
        next = log.readline()
        linecount += 1
        print("reading line:", linecount)

        #check if file ended
        if next == "":
            hasLine = False

        #handle the next line
        line = next[33:]
        if check_line(line, admin):
            trimmed_line = line[7:]
            name = get_player_name(trimmed_line)
            adv = get_advancement_name(trimmed_line)
            new_player_check(name)
            score_advancement(name, adv)
            print(name, "got", adv, "Total Score:", playersDict[name].get_score())

    return linecount

def end_match():
    print("ending....")
    #display scores
    for player in playersLogged:
        current = playersDict[player]
        print(current.get_name(), ":", current.get_score())
        #log scores
        current.log_score()
        current.set_status("Offline")
        write_best_scores()

    #prompt for another round
    print("Play another round?")
    time.sleep(60)
    #end_match_prompt(get_players_bests())

def end_match_prompt(bests):
    ending = Tk()
    #head = Label(ending, text="Scuffed% Scoring Prompt")

    scores_widget = Text(ending)
    restart_button = Button(ending, text="Play Another Round", command=replay(ending)).grid(row = 1, column = 0)
    end_button = Button(ending, text="End", command=end(ending)).grid(row = 2, column = 0)

    scores_widget.insert(END, bests)
    ending.mainloop()

def replay(ending):
    close_ending(ending)
    log = open_latest(path_key[0])
    run_match(admin_key[0], log, 0, 0, 0)

def end(ending):
    close_ending(ending)


#setup
print("Launching Scuffed%......")

#Launch the Window
root = Tk()
head = Label(root, text="Scuffed% Scoring Window")

admin_var = StringVar()
path_var = StringVar()
out_var = StringVar()
file_var = StringVar()

admin_prompt = Label(root, text="Admin MC Username").grid(row = 1)
admin_entry = Entry(root, textvariable=admin_var).grid(row = 1, column = 1)

path_prompt = Label(root, text="Path to log file").grid(row = 2)
path_entry = Entry(root, textvariable=path_var).grid(row = 2, column = 1)

output_prompt = Label(root, text="Path to output file").grid(row = 3)
output_entry = Entry(root, textvariable=out_var).grid(row = 3, column = 1)

file_prompt = Label(root, text="Score file name").grid(row = 4)
file_entry = Entry(root, textvariable=file_var).grid(row = 4, column = 1)

submit_button = Button(root,text = 'Submit', command = starting_input).grid(row = 5, column = 1)
root.mainloop()

#running match
create_scores(path_key[1], path_key[2])
log = open_latest(path_key[0])
print("launching match")
run_match(admin_key[0], log, 0, 0, 0)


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




