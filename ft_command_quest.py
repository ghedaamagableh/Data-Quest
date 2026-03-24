import sys
print("=== Command Quest ===")
if len(sys.argv) == 1:
    print("No arguments provided!")
    print( print("Program name:", sys.argv[0]))
    print("Total argument:",len(sys.argv))
else:
    print("program name:", sys.argv[0])
    print("Argument received:", len(sys.argv) -1)
    i = 1
    while i < len(sys.argv):
        print("Argument", i,":",sys.argv[i])
        i += 1
        print("Total argument:", len(sys.argv))