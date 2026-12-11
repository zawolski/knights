import os

#Implements an algorithm to implement the "game" in this numberphile video: https://www.youtube.com/watch?v=VgmDuBCayPw
#Accepts custom pieces

#class to define a space on the board. Part of a naive implementation, could be refactored to work without this to save memory
#at cost of code complexity
class space:
    def __init__(self, num, x_pos, y_pos):
        self.num = num
        self.x = x_pos
        self.y = y_pos
        self.pos = (y_pos, x_pos)
        self.occupant = 0

#class to describe a piece, or more importantly the legal moves it can make
class piece:
    def __init__(self, name, move_list):
        self.name = name
        self.moves = move_list

#function to make a 2d array with numbers spiralling from n^2 - 1 in the corner to 0 in the "center"
#again, part of a naive implentation. Could be reworked to spiral from the center to save memory
def make_spiral(n):
    grid = [["99" for _ in range(n)] for _ in range(n)] #initialize array with something. 99 doesnt matter
    
    x_pos = 0
    y_pos = 0

    x_dir = 1
    y_dir = 1

    cur_num = (n ** 2) - 1
    cur_side = n - 1

    spaces = {} #update the map of spaces as their coordinates are filled in on the grid

    grid[0][0] = cur_num
    spaces[cur_num] = space(cur_num, x_pos, y_pos)
    cur_num -= 1

    #Fill in 3 edges first as they don't follow the same pattern
    for i in range(cur_side):
        x_pos += x_dir
        grid[y_pos][x_pos] = cur_num
        spaces[cur_num] = space(cur_num, x_pos, y_pos)
        cur_num -= 1
    x_dir *= -1

    for i in range(cur_side):
        y_pos += y_dir
        grid[y_pos][x_pos] = cur_num
        spaces[cur_num] = space(cur_num, x_pos, y_pos)
        cur_num -= 1
    y_dir *= -1

    for i in range(cur_side):
        x_pos += x_dir
        grid[y_pos][x_pos] = cur_num
        spaces[cur_num] = space(cur_num, x_pos, y_pos)
        cur_num -= 1
    x_dir *= -1

    cur_side -= 1

    #fill in the rest of the grid
    while cur_side > 0:
        for i in range(cur_side):
            y_pos += y_dir
            grid[y_pos][x_pos] = cur_num
            spaces[cur_num] = space(cur_num, x_pos, y_pos)
            cur_num -= 1
        y_dir *= -1
        for i in range(cur_side):
            x_pos += x_dir
            grid[y_pos][x_pos] = cur_num
            spaces[cur_num] = space(cur_num, x_pos, y_pos)
            cur_num -= 1
        x_dir *= -1
        cur_side -= 1

    return grid, spaces

# check to see which of a piece's moves are on the board. Not needed

# def check_bounds(n, base, move_list):
#     valid_moves = []
#     for move in move_list:
#         y_pos = base[0] - move[0]
#         x_pos = base[1] + move[1]
#         if y_pos >= 0 and y_pos < n and x_pos >= 0 and x_pos < n:
#             valid_moves.append((y_pos, x_pos))
#     return valid_moves

#Check to see if a piece attacking the target square would be on the board. The opposite of check_bounds
def check_bounds_invert(n, base, move_list):
    valid_moves = []
    for move in move_list:
        y_pos = base[0] + move[0]
        x_pos = base[1] - move[1]
        if y_pos >=0 and y_pos < n and x_pos >= 0 and x_pos < n:
            valid_moves.append((y_pos, x_pos))
    return valid_moves

#takes a spiral grid, size of grid, map of spaces, and list of pieces and fills out the spaces map with the appropriate pieces
def play(n, grid, spaces, players_list):
    player_count = len(players_list)
    smallest_squares = [0] * player_count
    player_num = []
    for i in range(player_count):
        player_num.append(i + 1)
    
    player = 0

    while min(smallest_squares) < n ** 2:
        while smallest_squares[player] < n ** 2:
            if spaces[smallest_squares[player]].occupant != 0:
                smallest_squares[player] += 1
            else:
                valid_flag = 1
                other_players = player_num.copy()
                other_players.remove(other_players[player])
                for op in other_players:
                    visible = check_bounds_invert(n, spaces[smallest_squares[player]].pos, players_list[op - 1].moves)
                    for move in visible:
                        owner = spaces[grid[move[0]][move[1]]].occupant
                        if owner == op:
                            valid_flag = 0
                            break
                if valid_flag == 0:
                    smallest_squares[player] += 1
                else:
                    spaces[smallest_squares[player]].occupant = player_num[player]
                    smallest_squares[player] += 1
                    break
        player = (player + 1) % player_count

#Takes a grid size and a list of pieces and returns a filled in grid based on the rules of the game and valid moves of the pieces
#Generally how the code should be accessed.
def outcome(n, plist):
    grid, spaces = make_spiral(n)

    play(n, grid, spaces, plist)

    for i in range(n):
        for j in range(n):
            grid[i][j] = 0

    for i in range(n ** 2):
        y = spaces[i].y
        x = spaces[i].x 
        grid[y][x] = spaces[i].occupant

    return grid

#a function to load pieces from a text file
def load(file_name):
    with open(os.path.join("./pieces", file_name)) as f:
        data = f.read()
    move_list = []
    lines = data.split("\n")
    for line in lines:
        pos = line.split(",")
        move_list.append((int(pos[0]), int(pos[1])))
    return move_list
