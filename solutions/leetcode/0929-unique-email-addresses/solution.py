class Solution:
    def numUniqueEmails(self, emails):
        unique = set()
        for email in emails:
            local, domain = email.split('@')
            unique.add((local.split('+')[0].replace('.', ''), domain))
        return len(unique)
