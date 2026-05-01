class Media:
    def __init__(self, title, author, year):
        self.title = title
        self.author = author
        self.year = year

    def play(self):
        print(f"{self.title} ijro etilmoqda")


class Video(Media):
    def __init__(self, title, author, year, duration, quality):
        super().__init__(title, author, year)
        self.duration = duration
        self.quality = quality

    def play(self):
        super().play()
        print(f"Davomiyligi: {self.duration}")
        print(f"Sifati: {self.quality}")

    def pause(self):
        print("Video pauza qilindi")


v1 = Video("Python Darsi", "Ali", 2025, "15 minut", "1080p")

v1.play()
v1.pause()
