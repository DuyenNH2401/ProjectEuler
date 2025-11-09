

def fibo():
    f1, f2 = 1, 1
    fn = 0
    index = 3
    while len(str(fn)) <= 1000:
        fn = f1 + f2
        f1, f2 = f2, fn
        print(len(str(fn)), index)
        index+=1

if __name__ == '__main__':
    fibo()