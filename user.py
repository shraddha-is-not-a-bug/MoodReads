import json
import os
from shelf import Shelf
from book import Book

class User:
    def __init__(self, name, data_file="reading_data.json"):
        self.name = name
        self.shelf = Shelf()
        self.data_file = data_file
        self.load()

    def log_book(self, book):
        self.shelf.add_books(book)

    def show_insights(self):
        finished = [b for b in self.shelf.books if b.end_date is not None]
        print(f"\n{'='*40}")
        print(f"{self.name}'s Reading Insights")
        print(f"{'='*40}")
        print(f"  Total books : {len(self.shelf.books)}")
        print(f"  Finished    : {len(finished)}")

        if not finished:
            print("\n  Finish a book to see insights!")
            return

        print(f"\nStarting Mood vs Average Rating")
        print(f"{'-'*35}")
        mood_ratings = self.shelf.mood_to_rating_pattern()
        best_mood = max(mood_ratings, key=mood_ratings.get)
        for mood, avg in sorted(mood_ratings.items(), key=lambda x: -x[1]):
            tag = " ← best mood to read" if mood == best_mood else ""
            print(f"  {mood:<15} {avg:>4} ★{tag}")

        print(f"\nDid Books Improve Your Mood?")
        print(f"{'-'*35}")
        boost = self.shelf.mood_boost_count()
        total = sum(boost.values())
        if total:
            pct = round((boost['better'] / total) * 100)
            print(f"  Better  : {boost['better']} books ({pct}%)")
            print(f"  Neutral : {boost['neutral']} books")
            print(f"  Drained : {boost['drained']} books")
        print(f"\n{'='*40}\n")

    def save(self):
        with open(self.data_file, "w") as f:
            json.dump({
                "name": self.name,
                "books": [b.pack() for b in self.shelf.books]
            }, f, indent=2)

    def load(self):
        if os.path.exists(self.data_file):
            with open(self.data_file, "r") as f:
                data = json.load(f)
                self.shelf.books = [Book.unpack(d) for d in data.get("books", [])]