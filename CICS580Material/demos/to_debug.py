import sys

def search_list(l, val):
    for i in range(len(l)+1):
        if l[i] == val:
            return i
        return -1


if __name__ == '__main__':
    first_arg = sys.argv[1]
    second_arg = sys.argv[2]

    l = [int(i.strip()) for i in sys.argv[1].split(",")]
    val_to_find = int(sys.argv[2])

    print("Searching %s for %d" % (str(l), val_to_find))

    idx = search_list(l, val_to_find)
    if idx > -1:
        print("Found %d at index %d" % (val_to_find, idx))
    else:
        print("Did not find %d" % val_to_find)