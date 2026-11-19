class Team():
    def __init__(self, name, gk_quality, cb_quality, mf_quality, st_quality):
        self.name = name
        self.gk_quality = gk_quality
        self.cb_quality = cb_quality
        self.mf_quality = mf_quality
        self.st_quality = st_quality
        self.first_possession = (self.cb_quality + self.mf_quality) / 2


time_a = Team("Time A", 9, 7, 8, 5)
time_b = Team("Time B", 7, 6, 8, 9)


x = time_a.first_possession / (time_a.first_possession + time_b.first_possession)
y = time_b.first_possession / (time_a.first_possession + time_b.first_possession)
print(x + y)