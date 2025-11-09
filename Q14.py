def collatz(n):
    count = 0
    while True:
        if n == 1:
            count += 1
            return count
        if n % 2 == 0:
            count += 1
            n //= 2
        else:
            count += 1
            n = n*3+1
    return count

if __name__ == '__main__':
    count_list = []
    numb = 1000001
    while numb > 1:
        count_list.append((collatz(numb), numb))
        numb-= 1
    longest_collatz = max(count_list, key= lambda tup:tup[0])
    print(longest_collatz)