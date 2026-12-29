class Solution:
    def scoreValidator(self, events: list[str]) -> list[int]:
        runs = wickets = 0
        for event in events:
            if event == "W":
                wickets += 1
                if wickets == 10:
                    break
            elif event in ("NB", "WD"):
                runs += 1
            else:
                runs += int(event)
        return [runs, wickets]
