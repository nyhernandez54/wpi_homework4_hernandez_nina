def non_symmetric(square):
    for row in range(len(square)):
        for column in range(len(square)):
            if square[row][column] != square[column][row]:
                return True
    return False


def search(square, domains, row, column, k, count):
    if row == k:
        if non_symmetric(square) == True:
            for line in square:
                print(line)
            print()
            count += 1
        return count

    for number in domains[(row, column)]:
        new_domains = {}
        valid = True

        for cell in domains:
            if cell != (row, column):
                choices = []
                for value in domains[cell]:
                    keep = True
                    if cell[0] == row or cell[1] == column:
                        if value == number:
                            keep = False
                    if keep == True:
                        choices.append(value)

                new_domains[cell] = choices
                if len(choices) == 0:
                    valid = False

        if valid == True:
            square[row][column] = number

            if column == k - 1:
                count = search(square, new_domains, row + 1, 0, k, count)
            else:
                count = search(square, new_domains, row, column + 1, k, count)

            square[row][column] = 0

        if count == 2:
            return count

    return count


def main(k):
    square = []
    domains = {}

    for row in range(k):
        square.append([])
        for column in range(k):
            square[row].append(0)
            domains[(row, column)] = []

            for number in range(1, k + 1):
                domains[(row, column)].append(number)

    search(square, domains, 0, 0, k, 0)


main(3)
