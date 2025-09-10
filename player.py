from advancementLog import AdvancementLog


class Player:

    def __init__(self, name):
        self.score = 0
        self.scores = []
        self.name = name
        self.bestScore = 0
        self.currentAdvancements = AdvancementLog()

    def new_match(self):
        self.update_score()
        self.log_score()
        self.currentAdvancements = AdvancementLog()

    def get_name(self):
        return self.name

    def get_score(self):
        self.update_score()
        return self.score

    def get_advancement_count(self):
        return self.currentAdvancements.count_adv()

    def get_advancement(self, adv):
        self.currentAdvancements.updateAdvancement(adv)

    def update_score(self):
        self.score = self.currentAdvancements.get_total()

    def log_score(self):
        self.scores.append(self.score)
