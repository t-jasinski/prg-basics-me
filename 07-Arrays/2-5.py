# 5x5 cinema seating
# A = Available, B = Booked
cinema_seats = [
   ['A', 'A', 'B', 'A', 'A'],
   ['A', 'B', 'B', 'A', 'A'],
   ['A', 'A', 'A', 'A', 'B'],
   ['B', 'A', 'A', 'A', 'A'],
   ['A', 'B', 'A', 'A', 'A']
]

def seats_total(seats):
    total_seats = len(seats) * len(seats[0])
    return total_seats

def seats_available(seats):
   avaiable = 0
   for i in range (len(seats)):
      for j in range(len(seats[0])):
        if cinema_seats[i][j] == "A":
           avaiable+=1
   return avaiable

def seats_booked(seats):
   booked = 0
   for i in range (len(seats)):
      for j in range(len(seats[0])):
        if cinema_seats[i][j] == "B":
           booked+=1
   return booked

def seat_status(seats, row, place):
   result = ""
   if cinema_seats[row-1][place-1]== "A":
      result = "avaiable"
   else:
      result = "booked" 
   return result

print('CINEMA INFORMATION TABLE')
print('Total seats:', seats_total(cinema_seats))
print('Seats available:', seats_available(cinema_seats))
print('Seats booked:', seats_booked(cinema_seats))
print('Seat in row 1, place 1:', seat_status(cinema_seats, 1, 1))
print('Seat in row 5, place 5:', seat_status(cinema_seats, 5, 5))
print('Seat in row 3, place 5:', seat_status(cinema_seats, 3, 5))
