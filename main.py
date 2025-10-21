def table(pl1, pl2):
    zero = "X" if pl1[0] else("O" if pl2[0] else 0)
    one = "X" if pl1[1] else ("O" if pl2[1] else 1)
    two = "X" if pl1[2] else ("O" if pl2[2] else 2)
    three = "X" if pl1[3] else ("O" if pl2[3] else 3)
    four = "X" if pl1[4] else ("O" if pl2[4] else 4)
    five = "X" if pl1[5] else ("O" if pl2[5] else 5)
    six = "X" if pl1[6] else ("O" if pl2[6] else 6)
    seven = "X" if pl1[7] else ("O" if pl2[7] else 7)
    eight = "X" if pl1[8] else ("O" if pl2[8] else 8)
    print(f' {zero} | {one} | {two} ')
    print('-----------')
    print(f' {three} | {four} | {five} ')
    print('-----------')
    print(f' {six} | {seven} | {eight} ')

player1 = [0, 0, 0, 0, 0, 0, 0, 0, 0,0]
player2 = [0, 0, 0, 0, 0, 0, 0, 0, 0,0]

gameon = True
table(player1, player2)
p1 = int(input('player1 play first. Write the position : '))
player1[p1] = 1
table(player1, player2)

def checkWin(pl1, pl2):
    def sum(a, b, c):
        return a + b + c
    wins = [[0,1,2], [3,4,5], [6,7,8], [0,4,8], [2,4,6], [0,3,6], [1,4,7], [2,5,8]]
    for win in wins :
        if sum(pl1[win[0]], pl1[win[1]], pl1[win[2]]) == 3 :
            return "player1 wins"
        elif sum(pl2[win[0]], pl2[win[1]], pl2[win[2]]) == 3 :
            return "player2 wins"
    return -1

def checkVacancy(pl1, pl2, p1, p2):
    if pl1[p2] !=0 or pl2[p1] !=0 or pl1[p1] !=0 or pl2[p2]!= 0 :
        print("Invalid input. Please enter again.")
        return True
    else :
        return False

def play2():
    global gameon
    p2 = int(input("player2's turn : "))
    cv = checkVacancy(player1, player2, 9, p2)
    while cv :
        p2 = int(input("player2's turn : "))
        cv = checkVacancy(player1, player2, 9, p2)
    player2[p2] = int(1)
    cwin = checkWin(player1, player2)
    table(player1, player2)
    if cwin != -1:
        print(cwin)
        gameon = False

def play1():
    global gameon
    p1 = int(input("player1's turn : "))
    cv= checkVacancy(player1, player2, p1, 9)
    while cv :
        p1 = int(input("player1's turn : "))
        cv = checkVacancy(player1, player2, p1, 9)
    player1[p1] = int(1)
    cwin = checkWin(player1, player2)
    table(player1, player2)
    if cwin != -1:
        print(cwin)
        gameon = False

while gameon :
    play2()
    play1()
    if sum(player1) == 5 :
        print("Game Over")
        gameon = False






