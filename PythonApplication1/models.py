from pydantic import BaseModel, Field, field_validator
import re

# Задание 1.4: модель User (имя + id)
class User(BaseModel):
    name: str
    id: int

# Задание 1.5: модель UserAge (имя + возраст)
class UserAge(BaseModel):
    name: str
    age: int

# Задание 2.2: модель Feedback с валидацией длины и запрещённых слов
class Feedback(BaseModel):
    name: str = Field(..., min_length=2, max_length=50)
    message: str = Field(..., min_length=10, max_length=500)

    @field_validator('message')
    def check_bad_words(cls, v):
        bad_words = ['крингк', 'рофл', 'вайб']
        # Приводим к нижнему регистру и ищем слово как отдельное (с границами слова)
        lower_msg = v.lower()
        for word in bad_words:
            if re.search(rf'\b{word}\b', lower_msg):
                raise ValueError('Использование недопустимых слов')
        return v