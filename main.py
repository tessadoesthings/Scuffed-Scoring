from player import Player
import os

playersDict = {}
playersLogged = []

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

def run_game(admin, path):
    running = True
    log = open_latest(path)
    linecount = 356
    # check scores while running
    while running:
        next = log.readline()
        linecount += 1
        #print("reading line", linecount)

        #check if file ended
        #if next == "":
        #    running = False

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
print("MC Username of Admin: ")
admin = input()
print("Log File Path: ")
path = input().replace("\\", '/')

#running match
run_game(admin, path)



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




