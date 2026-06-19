books = {
    "technology": [
        "Python Crash Course",
        "Clean Code",
        "AI Basics"
    ],
    "business": [
        "Rich Dad Poor Dad",
        "The Lean Startup",
        "Atomic Habits"
    ],
    "science": [
        "Brief History of Time",
        "Cosmos",
        "The Selfish Gene"
    ]
}

print("Available Categories:")
for category in books:
    print("-", category)

choice = input("\nChoose a category: ").lower()

if choice in books:
    print("\nRecommended Books:")

    for book in books[choice]:
        print(book)

else:
    print("Category not available.")