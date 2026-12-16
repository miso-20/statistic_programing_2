# on terminal, run with the following command
# python file_name.py --argument1_name argument1_value --argument2_name argument2_value ... 
# python with_argparse.py
# python with_argparse.py --name "test"
# python with_argparse.py --integer 3 --real 0.5
# python with_argparse.py --option
# python with_argparse.py --selection second
# python with_argparse.py --name "test" --integer 5 --real 2.5 --option --selection second
# python with_argparse.py --help

# python with_argparse.py --integer
# python with_argparse.py --integer
# python with_argparse.py --integer
# ...
# python with_argparse.py --integer

import argparse


if __name__ == "__main__":

    # description on argument (인자) parser (변환기)
    parser = argparse.ArgumentParser(description="argparse example")

    # set name, datatype, and default value
    parser.add_argument("--name", type=str, default="example", help="label for the result")
    parser.add_argument("--integer", type=int, default=2, help="number of result lines; use 1 or more")
    parser.add_argument("--real", type=float, default=1.5, help="multiplier for each value")
    parser.add_argument("--option", action="store_true", help="print intermediate values") # option 안넣으면 False, 넣으면 True로 저장(기본값은 False)
    parser.add_argument("--selection", type=str, choices=["first", "second"], default="first",help="calculation to perform")

    # parse received arguments from command-line
    args = parser.parse_args()

    # save parsed arguments
    name = args.name
    integer = args.integer
    real = args.real
    option = args.option
    selection = args.selection

    # print variables
    print("name:", name, type(name))
    print("integer:", integer, type(integer))
    print("real:", real, type(real))
    print("option:", option, type(option))
    print("selection:", selection, type(selection))
