def create_matrix(n, row1, row2, col1, col2):
    matrix = [[0] * n for _ in range(n)]
    cnt = n ** 2
    while col1 <= col2 and row1 <= row2:

        for i in range(col2, col1 - 1, -1):
            matrix[row1][i] = cnt
            cnt -= 1
        row1 += 1

        for i in range(row1, row2 + 1):
            matrix[i][col1] = cnt
            cnt -= 1
        col1 += 1

        for i in range(col1, col2 + 1):
            matrix[row2][i] = cnt
            cnt -= 1
        row2 -= 1

        for i in range(row2, row1 - 1, -1):
            matrix[i][col2] = cnt
            cnt -= 1
        col2 -= 1

    return matrix


def sum_of_diagonals(n):
    total = 0
    top_line = 0
    bot_line = n - 1
    pos = 0

    while top_line < n//2 and bot_line > n//2:
        total += matrix[top_line][pos] + matrix[top_line][n-1-pos]
        top_line += 1

        total += matrix[bot_line][pos] + matrix[bot_line][n-1-pos]
        bot_line -= 1

        pos+=1

    return total+1


if __name__ == '__main__':
    n = int(input("size= "))

    col1, col2 = 0, n - 1
    row1, row2 = 0, n - 1

    matrix = create_matrix(n, row1, row2, col1, col2)
    total = sum_of_diagonals(n)

    print(total)