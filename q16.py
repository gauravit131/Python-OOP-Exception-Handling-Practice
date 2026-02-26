try:
    f = open("test.txt", "r")
    print(f.read())
except:
    print("File error")
finally:
    f.close()
    print("File closed")