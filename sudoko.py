# Q3: Sudoku

grid = [
[5,3,0,0,7,0,0,0,0],
[6,0,0,1,9,5,0,0,0],
[0,9,8,0,0,0,0,6,0],
[8,0,0,0,6,0,0,0,3],
[4,0,0,8,0,3,0,0,1],
[7,0,0,0,2,0,0,0,6],
[0,6,0,0,0,0,2,8,0],
[0,0,0,4,1,9,0,0,5],
[0,0,0,0,8,0,0,7,9]
]

def check(b,r,c,n):
    for i in range(9):
        if b[r][i]==n or b[i][c]==n:
            return False

    sr=r-r%3
    sc=c-c%3

    for i in range(3):
        for j in range(3):
            if b[sr+i][sc+j]==n:
                return False
    return True

def solve(b):
    for i in range(9):
        for j in range(9):
            if b[i][j]==0:
                for n in range(1,10):
                    if check(b,i,j,n):
                        b[i][j]=n
                        if solve(b):
                            return True
                        b[i][j]=0
                return False
    return True

solve(grid)

print("\nSudoku Solution:\n")
for r in grid:
    print(r)