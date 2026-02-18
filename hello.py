import sys

if len(sys.argv) < 2:
    print("Sorry, I need an argument!\nUsage:\tpython hello.py {your name here}")

else:
    name = sys.argv[1]
    print(f"Hello {name}!")
