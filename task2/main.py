from pymongo import MongoClient
from pymongo.server_api import ServerApi


try:
    client = MongoClient(
        "mongodb+srv://***:***@cluster0.sqvvegv.mongodb.net/?retryWrites=true&w=majority&appName=***",
        server_api=ServerApi('1')
    )

    db = client["cats_db"]
    collection = db["cats"]
except errors.ConnectionFailure as e:
    print(f"Could not connect to MongoDB: {e}")
    exit(1)

def create_cat(name: str, age: int, features: list):
    """
    Додає нового кота у колекцію.
    """
    try:
        doc = {
            "name": name,
            "age": age,
            "features": features
        }
        result = collection.insert_one(doc)
        print(f"Кота додано з _id: {result.inserted_id}")
    except errors.PyMongoError as e:
        print(f"Помилка додавання кота: {e}")


def read_all_cats():
    """
    Виводить всі записи з колекції.
    """
    try:
        cats = collection.find()
        for cat in cats:
            print(cat)
    except errors.PyMongoError as e:
        print(f"Помилка читання котів: {e}")


def read_cat_by_name(name: str):
    """
    Виводить інформацію про кота за ім'ям.
    """
    try:
        cat = collection.find_one({"name": name})
        if cat:
            print(cat)
        else:
            print(f"Кота з ім'ям '{name}' не знайдено.")
    except errors.PyMongoError as e:
        print(f"Помилка пошуку кота: {e}")


def update_cat_age(name: str, new_age: int):
    """
    Оновлює вік кота за ім'ям.
    """
    try:
        result = collection.update_one(
            {"name": name},
            {"$set": {"age": new_age}}
        )
        if result.matched_count:
            print(f"Вік кота '{name}' оновлено на {new_age}.")
        else:
            print(f"Кота з ім'ям '{name}' не знайдено.")
    except errors.PyMongoError as e:
        print(f"Помилка оновлення віку кота: {e}")


def add_feature_to_cat(name: str, feature: str):
    """
    Додає нову характеристику до списку features кота за ім'ям.
    """
    try:
        result = collection.update_one(
            {"name": name},
            {"$addToSet": {"features": feature}}
        )
        if result.matched_count:
            if result.modified_count:
                print(f"Характеристика '{feature}' додана коту '{name}'.")
            else:
                print(f"Характеристика '{feature}' вже існує у кота '{name}'.")
        else:
            print(f"Кота з ім'ям '{name}' не знайдено.")
    except errors.PyMongoError as e:
        print(f"Помилка додавання характеристики: {e}")


def delete_cat_by_name(name: str):
    """
    Видаляє запис кота за ім'ям.
    """
    try:
        result = collection.delete_one({"name": name})
        if result.deleted_count:
            print(f"Кота з ім'ям '{name}' видалено.")
        else:
            print(f"Кота з ім'ям '{name}' не знайдено.")
    except errors.PyMongoError as e:
        print(f"Помилка видалення кота: {e}")


def delete_all_cats():
    """
    Видаляє всі записи з колекції.
    """
    try:
        result = collection.delete_many({})
        print(f"Видалено {result.deleted_count} котів.")
    except errors.PyMongoError as e:
        print(f"Помилка видалення всіх котів: {e}")


if __name__ == "__main__":
    create_cat("barsik", 3, ["ходить в капці", "дає себе гладити", "рудий"])
    create_cat("murka", 2, ["сіра", "любить спати на ноутбуці", "грається з мотузками"])
    create_cat("leopold", 5, ["дружелюбний", "мудрий", "любить мультики"])
    create_cat("snezhok", 1, ["білий", "маленький", "активний"])

    print("Усі коти в колекції:")
    read_all_cats()

    print("\nІнформація про кота 'barsik':")
    read_cat_by_name("barsik")

    print("\nОновлення віку кота 'barsik':")
    update_cat_age("barsik", 4)

    print("\nДодавання характеристики 'любить рибу' коту 'barsik':")
    add_feature_to_cat("barsik", "любить рибу")

    print("\nВидалення кота 'barsik':")
    delete_cat_by_name("barsik")