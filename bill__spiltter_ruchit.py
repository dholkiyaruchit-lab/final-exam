
items = []
itemcategories = []
itemQuantities = []

while True:
    print("Welcome to Inventory List Analyzer!")

    itemname = input("Enter item name: ")
    itemcategory = input("Enter category: ")
    itemquantity = int(input("Enter quantity: "))

    items.append(itemname)
    itemcategories.append(itemcategory.lower())
    itemQuantities.append(itemquantity)

    choice = input("Do you want to add more items? (y/n): ")
    if choice.lower() != "y":
        break

print("\n=========== INVENTORY SUMMARY ===========")

totalItems = len(items)
print("Total Different Items:", totalItems)
print("Explanation: You entered", totalItems, "different items:", ", ".join(items) + ".")

totalQuantity = sum(itemQuantities)
print("\nTotal Quantity in Stock:", totalQuantity)
print("Explanation: Sum of all quantities:", " + ".join(map(str, itemQuantities)), "=", totalQuantity)


averageQuantity = totalQuantity / totalItems
print("\nAverage Quantity per Item:", averageQuantity)
print("Explanation: Average =", totalQuantity, "total /", totalItems, "items")


maxQuantity = max(itemQuantities)
maxitem = items[itemQuantities.index(maxQuantity)]
print("\nMost Stocked Item:", maxitem, "(", maxQuantity, "units )")
print("Explanation:", maxitem, "has the highest quantity among all items.")


minQuantity = min(itemQuantities)
minItem = items[itemQuantities.index(minQuantity)]
print("\nLeast Stocked Item:", minItem, "(", minQuantity, "units )")
print("Explanation:", minItem, "has the lowest quantity.")

uniqueCategories = set(itemcategories)
print("\n----------------------------------------")
print("Unique Categories in Inventory:", uniqueCategories)
print("Explanation: Categories are taken from user input and converted to lowercase.")
print("No duplicates are shown here.")


print("\n----------------------------------------")
print("📦Items Sorted by Quantity (High to Low):")
sortedItems = sorted(zip(itemQuantities, items), reverse=True)
for idx, (qty, item) in enumerate(sortedItems, start=1):
    print(f"{idx}. {item} - {qty} units")
print("Explanation: Items are sorted using the quantity field from highest to lowest.")


print("\n----------------------------------------")
print("📂 Categories in Alphabetical Order:")
sortedCategories = sorted(uniqueCategories)
for idx, cat in enumerate(sortedCategories, start=1):
    print(f"{idx}. {cat}")
print("Explanation: The set of unique categories was sorted alphabetically for display.")


print("\n=========== END OF REPORT ===========")



























