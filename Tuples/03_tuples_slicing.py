#Slicing means accessing a specific portion of a tupl
name = ("Ali","Yousuf","Ahmad","Rizwan")

print(name[:3])
print(name[0:])
print(name[1:2])
print(name[2:])
print(name[:])

# slicing with step the syntax of writing slicing with stp is print(name[start:end:step])
#start means the index where slicing begins end mean index where slicing ends
#step mean who many position moves farword each time
print(name[::1]) 
print(name[1:4:1]) 
print(name[::]) 
print(name[:4:3])
