class AdvancementLog:

    def __init__(self):
        self.total = 0
        self.count = 0
        self.advancements = \
            {
                "Stone_Age":[False, 2], #Minecraft Tab
                "Getting_an_Upgrade":[False, 2],
                "Acquire_Hardware":[False, 2],
                "Suit_Up":[False, 3],
                "Isnt_It_Iron_Pick":[False, 2],
                "Hot_Stuff":[False, 3],
                "Not_Today_Thank_You":[False, 3],
                "Ice_Bucket_Challenge":[False, 5],
                "Diamonds!":[False,7],
                "We_Need_to_Go_Deeper":[False, 12],
                "Cover_Me_With_Diamonds":[False, 14],
                "Enchanter":[False, 16],
                "Zombie_Doctor":[False, 18],
                "Eye_Spy":[False, 25],
                "The_End?":[False, 20],
                "Return_to_Sender":[False, 16], #The Nether
                "Those_Were_the_Days":[False, 12],
                "Hidden_in_the_Depths":[False, 12],
                "Subspace_Bubble":[False, 14],
                "A_Terrible_Fortress":[False, 12],
                "Who_is_Cutting_Onions?":[False, 8],
                "Oh_Shiny":[False, 8],
                "This_Boat_Has_Legs":[False, 10],
                "Uneasy_Alliance":[False, 30],
                "War_Pigs":[False, 8],
                "Cover_Me_in_Debris":[False, 100],
                "Spooky_Scary_Skeleton":[False, 15],
                "Into_Fire":[False, 9],
                "Not_Quite_Nine_Lives":[False, 8],
                "Hot_Tourist_Destinations":[False, 16],
                "Withering_Heights":[False, 40],
                "Local_Brewery":[False, 10],
                "Bring_Home_The_Beacon":[False, 125],
                "A_Furious_Cocktail":[False, 150],
                "Beaconator":[False, 35],
                "How_Did_We_Get_Here":[False, 200],
                "Free_the_End":[False, 35], #The End
                "The_Next_Generation":[False, 15],
                "Remote_Getaway":[False, 15],
                "The_End..._Again...":[False, 30],
                "You_Need_a_Mint":[False, 10],
                "The_City_at_the_End_of_the_Game":[False, 25],
                "Skys_the_Limit":[False, 25],
                "Great_View_From_Up_Here":[False, 14],
                "Voluntary_Exile":[False, 10], #Adventure
                "Country_Lode_Take_Me_Home":[False, 20],
                "Monster_Hunter": [False, 3],
                "What_a_Deal!":[False, 4],
                "Sticky_Situation":[False, 28],
                "Ol_Betsy":[False, 4],
                "Sweet_Dreams":[False, 2],
                "Hero_of_the_Village":[False, 65],
                "A_Throwaway_Five":[False, 35],
                "Take_Aim":[False, 2],
                "Monsters_Hunted":[False, 175],
                "Postmortal":[False, 50],
                "Hired_Help":[False, 15],
                "Two_Birds_One_Arrow":[False, 60],
                "Whos_the_Pillager_Now":[False, 10],
                "Arbalistic":[False, 55],
                "Adventuring_Time":[False, 125],
                "Very_Very_Fightening":[False, 40],
                "Sniper_Duel":[False, 50],
                "Bullseye":[False, 25],
                "Bee_Our_Guest":[False, 10], #Husbandry
                "The_Parrots_and_the_Bats":[False, 2],
                "Best_Friends_Forever":[False, 3],
                "Fishy_Business":[False, 4],
                "Total_Beelocation":[False, 15],
                "A_Seedy_Place":[False, 2],
                "Two_by_Two":[False, 125],
                "A_Complete_Catalogue":[False, 60],
                "Tactical_Fishing":[False, 4],
                "A_Balanced_Diet":[False, 125],
                "Serious_Dedication":[False, 45]
            }

    def sumAdvancements(self):
        self.total = 0
        for adv in self.advancements:
            info = self.advancements[adv]
            if info[0]:
                self.total += info[1]

        return self.total

    def updateAdvancement(self, adv):
        self.advancements[adv][0] = True

    def count_adv(self):
        self.total = 0
        for adv in self.advancements.values():
            if adv[1]:
                self.total += 1

    def get_total(self):
        self.sumAdvancements()
        return self.total