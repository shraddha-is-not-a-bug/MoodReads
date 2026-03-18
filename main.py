from datetime import date
from book import Book
from user import User

user1 = User("Katherine")
user2 = User("Damon")

b1 = Book("Anxious People", "Fredrik Backman", "Happy", 422)
b1.start_reading("sad", date(2024, 1, 5))
b1.finish_reading("happy", 5, date(2024, 1, 15))

b2 = Book("Good Vibes, Good Life", "Vex King", "Self-Help", 320)
b2.start_reading("scared", date(2024, 2, 1))
b2.finish_reading("calm", 4, date(2024, 2, 25))

b3 = Book("The Shining", "Stephan King", "Thriller", 336)
b3.start_reading("calm", date(2024, 3, 1))
b3.finish_reading("thrilled", 5, date(2024, 3, 9))

user1.log_book(b1)
user1.log_book(b2)
user2.log_book(b3)

user1.show_insights()
user1.save()

user2.show_insights()
user2.save()

# test AI mood detection
print("\n--- Testing AI Mood Detection ---")
b_test = Book("Gone Girl", "Gillian Flynn", "Thriller", 422)
detected = b_test.detect_mood("I was really nervous and scared before starting this book")
print(f"Detected mood: {detected}")