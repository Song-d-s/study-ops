class Spreadsheet:
    def __init__(self, rows):
        self.cells = {}

    def setCell(self, cell, value):
        self.cells[cell] = value

    def resetCell(self, cell):
        self.cells.pop(cell,None)

    def getValue(self, formula):
        return sum(int(x) if x.isdigit() else self.cells.get(x,0) for x in formula[1:].split('+'))
