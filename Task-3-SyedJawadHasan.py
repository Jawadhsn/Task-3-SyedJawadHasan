# AI Recommendation System

print("=== AI Recommendation System ===")

print("\nSelect your interest:")
print("1. Movies")
print("2. Books")
print("3. Courses")

choice = input("\nEnter your choice (1-3): ")

if choice == "1":
    print("\nRecommended Movies:")
    print("- Inception")
    print("- Avengers: Endgame")
    print("- Interstellar")

elif choice == "2":
    print("\nRecommended Books:")
    print("- Atomic Habits")
    print("- The Alchemist")
    print("- Rich Dad Poor Dad")

elif choice == "3":
    print("\nRecommended Courses:")
    print("- Python Programming")
    print("- Machine Learning")
    print("- Artificial Intelligence")

else:
    print("\nInvalid choice! Please run the program again and select a valid option.")

print("\nThank you for using the AI Recommendation System!")