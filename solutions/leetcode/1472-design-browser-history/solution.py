class BrowserHistory:
    def __init__(self,homepage):
        self.pages=[homepage]
        self.i=0
    def visit(self,url):
        self.i+=1
        self.pages[self.i:]=[url]
    def back(self,steps):
        self.i=max(0,self.i-steps)
        return self.pages[self.i]
    def forward(self,steps):
        self.i=min(len(self.pages)-1,self.i+steps)
        return self.pages[self.i]
