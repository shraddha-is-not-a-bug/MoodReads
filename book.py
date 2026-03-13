from datetime import date

#create a class
class Book:

    #define constructor
    def __init__(self, title, author, genre, total_pages):
        self.title = title
        self.author = author
        self.genre = genre
        self.total_pages = total_pages
        self.start_date = None
        self.end_date = None
        self.mood_start = None
        self.mood_end = None
        self.rating = None

    #define method for when the user start the book
    def start_reading(self, mood_start, start_date):
        self.mood_start = mood_start
        self.start_date = start_date

    #define method for when the user finish the book
    def finish_reading(self, mood_end, rating, end_date):
        self.mood_end = mood_end
        self.rating = rating
        self.end_date = end_date

    #define method to calculate days taken to finish the book
    def days_to_finish(self):
        delta = self.end_date - self.start_date
        return delta.days

    #convert book object into a dictionary for JSON storage
    def pack(self):
        return {
            "title": self.title,
            "author": self.author,
            "genre": self.genre,
            "total_pages": self.total_pages,
            "start_date": self.start_date.isoformat() if self.start_date else None,
            "end_date": self.end_date.isoformat() if self.end_date else None,
            "mood_start": self.mood_start,
            "mood_end": self.mood_end,
            "rating": self.rating
        }

    #rebuild a book object from a dictionary
    @classmethod
    def unpack(cls, data):
        book = cls(data["title"], data["author"], data["genre"], data["total_pages"])
        book.start_date = date.fromisoformat(data["start_date"]) if data["start_date"] else None
        book.end_date = date.fromisoformat(data["end_date"]) if data["end_date"] else None
        book.mood_start = data["mood_start"]
        book.mood_end = data["mood_end"]
        book.rating = data["rating"]
        return book