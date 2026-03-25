import math

def intToXY(pos):
    x = int(math.floor(pos/8))
    y = int(pos%8)
    return (x, y)


def XYToInt(x, y):
    return x + y * 8


def getValidMoves(x, y):
    all_moves = []
    all_moves.append((x+2, y+1))
    all_moves.append((x+2, y-1))
    all_moves.append((x-2, y+1))
    all_moves.append((x-2, y-1))
    all_moves.append((x+1, y+2))
    all_moves.append((x+1, y-2))
    all_moves.append((x-1, y+2))
    all_moves.append((x-1, y-2))

    valid_moves = []
    for (x, y) in all_moves:
        if(x >= 0 and x < 8 and y >= 0  and y < 8):
            valid_moves.append((x, y))

    return valid_moves


def solution(src, dest):
    if src == dest:
        return 0

    srcx, srcy = intToXY(src)
    dstx, dsty = intToXY(dest)
    
    moves = getValidMoves(srcx, srcy)
    renew = []

    depth = 0 

    while True:
        depth += 1

        for move in moves:
            if move[0] == dstx and move[1] == dsty:
                return depth
            renew.extend(getValidMoves(move[0], move[1]))

        moves = renew
        renew = []

print(solution(19,36))