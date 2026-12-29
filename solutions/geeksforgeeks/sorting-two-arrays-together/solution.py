class Solution:
    def sortRecords(self, employee, salary):
        return [name for pay,name in sorted(zip(salary,employee))]
