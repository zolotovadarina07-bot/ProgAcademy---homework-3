i = 1
row_count = 4
stars_count = 5
while i <= row_count:
    if i == 1 or i == row_count:
        stars = 1
        while stars <= stars_count:
            print('*', end='')
            stars = stars + 1
        print()
    else:
        stars = stars + 1
        print('*', end='')
        print(' ' * (stars_count - 2), end='')
        print('*')
    i = i + 1