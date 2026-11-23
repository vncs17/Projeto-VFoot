class Team():
    def __init__(self, name, gk_quality, cb_quality, mf_quality, st_quality):
        self.name = name
        self.gk_quality = gk_quality
        self.cb_quality = cb_quality
        self.mf_quality = mf_quality
        self.st_quality = st_quality
        self.average_quality = (self.gk_quality + self.cb_quality + self.mf_quality + self.st_quality) / 4

    def first_possession(self):
        return (self.cb_quality + self.mf_quality) / 2