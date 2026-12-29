class FizzBuzz:
    def __init__(self,n):
        from threading import Condition
        self.cv=Condition()
        self.n=n
        self.i=1
    def run(self,kind,fn):
        with self.cv:
            while self.i<=self.n:
                k=(self.i%3==0)+2*(self.i%5==0)
                if k!=kind:
                    self.cv.wait()
                    continue
                if kind: fn()
                else: fn(self.i)
                self.i+=1
                self.cv.notify_all()
    def fizz(self,printFizz):
        self.run(1,printFizz)
    def buzz(self,printBuzz):
        self.run(2,printBuzz)
    def fizzbuzz(self,printFizzBuzz):
        self.run(3,printFizzBuzz)
    def number(self,printNumber):
        self.run(0,printNumber)
