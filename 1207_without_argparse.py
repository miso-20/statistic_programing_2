
# argparse로 입력받는 대신 코드에서 값을 직접 지정한다.
name = "example"
integer = 2
real = 1.5
option = False
selection = "first" # out of ["first", "second"]

if __name__ == "__main__":

    # name = "example"
    # integer = 2
    # real = 1.5
    # option = False
    # selection = "first"

    print("name:", name, type(name))
    print("integer:", integer, type(integer))
    print("real:", real, type(real))
    print("option:", option, type(option))
    print("selection:", selection, type(selection))
