#define a class for shelf
class Shelf:

#define a constructor
    def __init__(self):
        self.books = []

#define a method to add books to the shelf
    def add_books(self, book):
        self.books.append(book)

#define a method to filter books by its genre
    def filter_books_by_genre(self):
        pass

#define a method 
    def mood_to_rating_pattern(self):
        #add a dictionary for ratings in each mood
        mood_ratings = {}
        for book in self.books:
            if book.mood_start not in mood_ratings:
                mood_ratings[book.mood_start] = []
            mood_ratings[book.mood_start].append(book.rating)
        result = {}
        for mood, ratings in mood_ratings.items():
            result[mood] = round(sum(ratings) / len(ratings), 1)
        return result
    

#define an array for different moods
    def mood_boost_count(self):
        mood_rank = ["sad", "bored", "scared", "calm", "thrilled", "happy"]
        better = 0
        neutral = 0
        drained = 0
        for book in self.books:
            start_rank = mood_rank.index(book.mood_start)
            end_rank = mood_rank.index(book.mood_end)
            if end_rank > start_rank:
                better += 1
            elif end_rank == start_rank:
                neutral += 1
            else:
                drained += 1
        return {"better": better, "neutral": neutral, "drained": drained}
