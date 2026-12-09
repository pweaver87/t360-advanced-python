#print ("hello world")

# product1Name = "Green Tea"
# product2Name = "Black Tea"
# product3Name = "White Tea"

# print(product1Name)
# print(product2Name)
# print(product3Name)

productNames = ["Green Tea", "Black Tea", "White Tea"]
# print(productNames[0])
# print(productNames[1])
# print(productNames[2])

for productName in productNames:
    print(productName)

myList = ["Peti", 48]
for item in myList:
    print(item)

myList = [2,5,22,64,21]
sum = 0
for item in myList:
    sum += item
#print(sum)

productNames[0] = "Red Tea"

productNames.append("Oolong Tea") # lista végére
productNames.insert(1, "Herbal Tea") # beszúrás a megadott helyre
productNames.remove("Black Tea") #törlés
productNames.pop(3)

for productName in productNames:
    print(productName)

print("------")

for productName in productNames[1:3]:
    print(productName)

if "Chamomile Tea" in productNames:
    print("Chamomile Tea is in the list")