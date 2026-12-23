from colors import Colors

# ======== VARIABLES ======== #

colors = Colors()

grid = [
    [' ', ' ', ' '],
    [' ', ' ', ' '],
    [' ', ' ', ' ']
]

playing = True
count = 0

# ======== FUNCTIONS ======== #

def build_col(row, column, reset):
    if column != 2:
        print(f"{reset}{grid[row][column]}|", end="")
    else:
        print(f"{grid[row][column]}")

def build_grid():
    for row in range(0, 3):
        for column in range(0, 3):
            if row != 2:
                build_col(row, column, colors.UNDERLINE)
            else:
                build_col(row, column, colors.END)
    print("\n")


def check_values(values):
    global playing
    if " " not in values:
        if all(x == values[0] for x in values):
            playing = False

def checker():
    values = []

    # Check for horizontal win
    for row in grid:
        check_values(row)

    # Check for vertical win
    for column in range(0, 3):
        for row in range(0, 3):
            values.append(grid[row][column])
        check_values(values)
        values.clear()

    # Check for negative diagonal win
    for value in range(0, 3):
        values.append(grid[value][value])
    check_values(values)
    values.clear()

    # Check for positive diagonal win
    values.append(grid[0][2])
    values.append(grid[1][1])
    values.append(grid[2][0])
    check_values(values)


def ask_input():
    global count

    while True:
        if count % 2 == 0:
            user = str(input("Player 1, Which Square >>> "))
        else:
            user = str(input("Player 2, Which Square >>> "))

        xy = user.split(", ")

        # Both Indexes Are Present
        if len(xy) != 2:
            print(f"{colors.LIGHT_RED}X, Y NOT PRESENT{colors.END}")
            continue

        # Convert to int
        try:
            userx = int(xy[0])
            usery = int(xy[1])
        except ValueError:
            print(f"{colors.LIGHT_RED}NOT INT{colors.END}")
            continue

        # Both Num < 2
        if (not 0 <= userx <= 2) or (not 0 <= usery <= 2):
            print(f"{colors.LIGHT_RED}INCORRECT RANGE{colors.END}")
            continue

        return userx, usery


def fill_grid(x, y):
    global count

    square = grid[x][y]

    if square == " ":
        if count % 2 == 0:
            grid[x][y] = f"X"
        else:
            grid[x][y] = "O"
        return True
    print(f"{colors.LIGHT_RED}ALREADY FILLED{colors.END}")
    return False


def main():
    global count

    user_x, user_y = ask_input()
    if fill_grid(user_x, user_y):
        build_grid()
        checker()
        count += 1

# ======== MAIN ======== #

print(f"Welcome to Text Based {colors.RED}Tic-Tac-Go!{colors.END}")
print(f"{colors.GREEN}Player 1 is X{colors.END} and {colors.BLUE}Player 2 is O{colors.END}")
print(f"\nIndexes Start At {colors.LIGHT_PURPLE}ZERO{colors.END} {colors.LIGHT_RED}NOT 1{colors.END}")
print(f"Input format is {colors.ORANGE}ROW, COL{colors.END}")
print(f"{colors.YELLOW}ENJOY!\n{colors.END}")

while playing:
    main()

if (count - 1) % 2 == 0:
    print(f"{colors.GREEN}PLAYER 1{colors.END} WON!")
else:
    print(f"{colors.BLUE}PLAYER 2{colors.END} WON!")

