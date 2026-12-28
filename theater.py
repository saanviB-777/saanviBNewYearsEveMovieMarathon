# New Year's Eve Movie Marathon
# Write your program in this file. It's the one you turn in.
# Work in order: Level 1 first, then 2, 3, 4, 5. Run "python check.py" any time.
#
# My plan:
#

from data import CHART, EVENTS, SHOWS


# -------- Level 1 --------
# Every open seat, as a list of (row, seat).
def open_seats(chart):
    openSeats = []
    for row in range(len(chart)):
        for seat in range(len(chart[row])):
            if chart[row][seat] == "O":
                openSeats.append((row + 1, seat + 1))
    return openSeats

# -------- Level 2 --------
# Every way to seat `size` people side by side in one row.
# Each way is a list of (row, seat).
def all_spots(chart, size):
    spots = []
    for row in range(len(chart)):
      for seat in range(len(chart[row])-size+1):
        available = []
        if chart[row][seat:seat+size]=="O" * size:
            for i in range(size):
                available.append((row + 1, seat + i + 1))
            spots.append(available)
    #print(spots)
    return spots

# -------- Level 3 --------
# The (row, seat) of the leftmost seat of the best spot, or None.
# The README has the space rule, the distance rule and the tie rules.
def best_spot(chart, size):
    middleRow= (len(chart) +1)/2
    spots = all_spots(chart, size)
    bestSpot = None
    bestDistance = None
    for spot in spots:
        row,seat = spot[0]
        seats = chart[row-1]
        #space condition: check if the seat to the left and right of the group is open or if the group is at the edge of the row
        leftOpen = seat==1 or seats[seat-2]=="O"
        rightOpen = seat+size-1==len(seats) or seats[seat+size-1]=="O"
        if leftOpen and rightOpen:
            #distance condition: calculate the distance from the middle of the row and the middle of the group
            middleSeat = (len(seats)+1)/2
            groupMiddle = (seat+seat+size-1)/2
            distance =abs(row-middleRow)+abs(groupMiddle-middleSeat)
            #tie condition: if the distance is the same, choose the one with the lowest row number, and if that is the same, choose the one with the lowest seat number
            tieKey = (-distance, row, -seat)
            if bestSpot is None or tieKey>bestDistance:
                bestDistance = tieKey
                bestSpot = (row, seat)
    return bestSpot

# -------- Level 4 --------
# Run a night of bookings and cancellations.
# Returns (final_chart, seated, waitlist).
def run_night(chart, events):
    finalChart = chart.copy()
    seated = {}
    waitlist = []
    sizes= {}
    for event in events:
        action, name = event[0], event[1]
        if action == "book":
            size = event[2]
            sizes[name] = size
            spot = best_spot(finalChart, size)
            if spot is not None:
                row, leftSeat = spot
                rowIndex = row - 1
                oldRow = finalChart[rowIndex]
                newRow = oldRow[:leftSeat - 1] + "X" * size + oldRow[leftSeat - 1 + size:]
                finalChart[rowIndex] = newRow
                sizes[name] = size
                seated[name] = spot
            else:
                waitlist.append(name)
        elif action == "cancel":
            if name in seated:
                row, leftSeat = seated[name]
                size = sizes[name]
                rowIndex = row - 1
                start = leftSeat - 1
                oldRow = finalChart[rowIndex]
                finalChart[rowIndex] = oldRow[:start] + "O" * size + oldRow[start + size:]
                del seated[name]
                del sizes[name]
            elif name in waitlist:
                waitlist.remove(name)
                del sizes[name]
            remaining = []
            for waitingName in waitlist:
                size = sizes[waitingName]
                spot = best_spot(finalChart, size)
                if spot is not None:
                    row, leftSeat = spot
                    rowIndex = row - 1 
                    start = leftSeat - 1
                    oldRow = finalChart[rowIndex]
                    finalChart[rowIndex] = oldRow[:start] + "X" * size +  oldRow[start + size:]
                    seated[waitingName] = spot
                else:
                    remaining.append(waitingName)
            waitlist = remaining
    
    return finalChart, seated, waitlist







# -------- Level 5 --------
# One spot per show for a group that stays all night, with the fewest moves.
def marathon_plan(shows, size):
    


if __name__ == "__main__":
    # Try your functions here.
    print(open_seats(CHART))
