from fastapi import FastAPI
from fastapi.responses import FileResponse
from models import User, UserAge, Feedback

app = FastAPI()

# Для задания 1.4: предопределённый пользователь
user = User(name="Иван Иванов", id=1)  # замените на своё имя

# Для заданий 2.1/2.2: хранилище отзывов
feedbacks = []

# Задание 1.2: корневой маршрут возвращает HTML-страницу
@app.get("/")
async def root():
    return FileResponse("index.html")

# Задание 1.3: POST /calculate с двумя числами в query parameters
@app.post("/calculate")
async def calculate(num1: float, num2: float):
    return {"result": num1 + num2}

# Задание 1.4: GET /users возвращает данные пользователя
@app.get("/users")
async def get_user():
    return user

# Задание 1.5: POST /user принимает JSON с именем и возрастом,
# возвращает расширенный объект с полем is_adult
@app.post("/user")
async def check_adult(user_data: UserAge):
    return {
        "name": user_data.name,
        "age": user_data.age,
        "is_adult": user_data.age >= 18
    }

# Задания 2.1 и 2.2: POST /feedback с валидацией (модель Feedback уже содержит все проверки)
@app.post("/feedback")
async def create_feedback(fb: Feedback):
    # Сохраняем отзыв в список
    feedbacks.append(fb.dict())
    return {"message": f"Спасибо, {fb.name}! Ваш отзыв сохранён."}