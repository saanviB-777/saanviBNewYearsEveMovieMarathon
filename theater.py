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
            print(len(spots))
    return spots

# -------- Level 3 --------
# The (row, seat) of the leftmost seat of the best spot, or None.
# The README has the space rule, the distance rule and the tie rules.
def best_spot(chart, size):
    return None


# -------- Level 4 --------
# Run a night of bookings and cancellations.
# Returns (final_chart, seated, waitlist).
def run_night(chart, events):
    return None


# -------- Level 5 --------
# One spot per show for a group that stays all night, with the fewest moves.
def marathon_plan(shows, size):
    return None


if __name__ == "__main__":
    # Try your functions here.
    print(open_seats(CHART))
