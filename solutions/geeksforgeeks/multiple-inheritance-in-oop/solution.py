class Batsman:
    def setRuns(self,runs):
        self.runs = runs
class Bowler:
    def setWickets(self,wickets):
        self.wickets = wickets
class AllRounder(Batsman,Bowler):
    def setName(self,name):
        self.name = name
    def getRating(self):
        return self.runs + 20*self.wickets
    def display(self):
        print(self.name,self.runs,self.wickets,self.getRating())
