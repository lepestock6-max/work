class Gamer:
    def __init__(self, name, age, nickname, email):
        self.name = name
        self.age = age
        self.nickname = nickname
        self.email = email

    def info(self):  
        print(
            f"Привет, меня зовут {self.name}, мне {self.age} лет. "
            f"Всегда на связи по {self.email}. "
            f"Ищи меня в игре по нику {self.nickname}"
        )



if __name__ == "__main__":
    gamer = Gamer("Иван", 14, "John", "john@gmail.com")
    gamer.info()
