productNames=("Green Tea", "Black Tea", "White Tea")

print(productNames[0])
#productNames[0] = "Red Tea"

grey =(120,120,120)


def intensify(color):
    r,g,b=color
    return (int(r*1.1),int(g*1.1),int(b*1.1))

print(intensify(grey))
print(intensify((100,150,200)))