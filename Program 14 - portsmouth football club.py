class players:
    
    
    def __init__ (self, first, last, age, position):
        self.first = first
        self.last = last
        self.age = age
        self.position = position

    
    def fullname(self):
        return '{} {}'.format(self.first, self.last)
    

player_1 = players("Matt", "RitchiE", 36, "Midfielder")
player_2 = players("Jordan", "Archer", 34, "Goalkeeper")
player_3 = players("Marlon", "Pack", 34, "Midfiender")
player_4 = players("John", "Swift", 30, "Midfielder")
player_5 = players("Connor", "Ogilivie", 29, "Defender")
player_6 = players("Josh", "Murphy", 30, "Midfielder")
player_7 = players("Ben", "Killip", 30, "Goalkeeeper")
player_8 = players("Colby", "Bishop", 29, "Forward")
player_9 = players("Regan", "Poole", 27, "Defender")
player_10 = players("Tom", "Mcintyre", 27, "Defender")
player_11 = players("Nicolas", "Schmid", 28, "Goalkeeper")
player_12 = players("Jordan", "Williams", 26, "Defender")
Player_13 = players("Andre", "Dozzell", 26, "Midfielder")
player_14 = players("Callum", "Long", 27, "Forward")
player_15 = players("Conor", "Shaughnessy", 29, "Defender")
player_16 = players("Luke", "Roux", 25, "Midfielder")
player_17 = players("Mark", "Kosznovszky", 23, "Midfielder")
player_18 = players("Adrian", "Segecic", 21, "Midfielder")
player_19 = players("Terry", "Devlin", 22, "Midfielder")
player_20 = players("Harvey", "Blair", 22, "Forward")
player_21 = players("Abdoulaye", "Kamara", 21, "Midfielder")
player_22 = players("Florian", "Bianchini", 24, "Midfielder")
player_23 = players("Zak", "Swanson", 25, "Defender")
player_24 = players("Jacob", "Farrell", 23, "Defender")
player_25 = players("Thomas", "Waddingham", 20, "Forward")
player_26 = players("Ibane", "Bowat", 23, "Defender")
player_27 = players("Yang", "Min-Hyeok", 19, "Midfielder")
player_28 = players("Hayden", "Mathews", 21, "Defender")

print (player_1.fullname())