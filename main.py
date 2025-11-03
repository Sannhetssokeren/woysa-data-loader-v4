from database_config import DatabaseConnection
from models import Supplier, Product, Order

# Используем SQLite файл для постоянного хранения данных
DATABASE_URL = "sqlite:///shop.db"

# Создаем подключение
db_conn = DatabaseConnection(DATABASE_URL)

# Создаем таблицы в БД
db_conn.create_tables()
print("Таблицы созданы.")

# --- Демонстрация работы с БД ---

# 1. Добавление данных (Create)
session = db_conn.get_session()
try:
    # Создаем поставщика
    supplier1 = Supplier(name="Поставщик А", contact_info="Контакт 1")
    session.add(supplier1)
    session.flush() # flush() позволяет получить id нового объекта без commit

    # Создаем товар, связанный с поставщиком
    product1 = Product(name="Товар 1", description="Описание 1", price=100.0, supplier_id=supplier1.id)
    session.add(product1)
    session.flush()

    # Создаем заказ, связанный с товаром
    order1 = Order(order_number="ORD-001", customer_name="Клиент 1", total_amount=100.0, product_id=product1.id)
    session.add(order1)

    session.commit()
    print("Данные добавлены (поставщик, товар, заказ).")
except Exception as e:
    session.rollback()
    print(f"Ошибка при добавлении данных: {e}")
finally:
    session.close()

# 2. Чтение данных (Read)
session = db_conn.get_session()
try:
    # Получаем всех поставщиков
    suppliers = session.query(Supplier).all()
    print("\n--- Поставщики ---")
    for s in suppliers:
        print(s)

    # Получаем товары поставщика
    if suppliers:
        supplier_products = session.query(Product).filter(Product.supplier_id == suppliers[0].id).all()
        print(f"\n--- Товары поставщика '{suppliers[0].name}' ---")
        for p in supplier_products:
            print(p)

    # Получаем заказы
    orders = session.query(Order).all()
    print("\n--- Заказы ---")
    for o in orders:
        print(o)

    # Получаем заказ по номеру
    order_by_num = session.query(Order).filter(Order.order_number == "ORD-001").first()
    print(f"\n--- Заказ с номером 'ORD-001' ---")
    print(order_by_num)

except Exception as e:
    print(f"Ошибка при чтении данных: {e}")
finally:
    session.close()

# 3. Обновление данных (Update)
session = db_conn.get_session()
try:
    order_to_update = session.query(Order).filter(Order.order_number == "ORD-001").first()
    if order_to_update:
        print(f"\n--- Обновление заказа '{order_to_update.order_number}' ---")
        print(f"Старая сумма: {order_to_update.total_amount}")
        order_to_update.total_amount = 150.0 # Обновляем сумму
        session.commit()
        print(f"Новая сумма: {order_to_update.total_amount}")
        print("Заказ обновлен.")
except Exception as e:
    session.rollback()
    print(f"Ошибка при обновлении данных: {e}")
finally:
    session.close()

# 4. Чтение после обновления
session = db_conn.get_session()
try:
    updated_order = session.query(Order).filter(Order.order_number == "ORD-001").first()
    print(f"\n--- Заказ 'ORD-001' после обновления ---")
    print(updated_order)
except Exception as e:
    print(f"Ошибка при чтении данных после обновления: {e}")
finally:
    session.close()

# 5. Удаление данных (Delete)
session = db_conn.get_session()
try:
    order_to_delete = session.query(Order).filter(Order.order_number == "ORD-001").first()
    if order_to_delete:
        print(f"\n--- Удаление заказа '{order_to_delete.order_number}' ---")
        session.delete(order_to_delete)
        session.commit()
        print("Заказ удален.")
except Exception as e:
    session.rollback()
    print(f"Ошибка при удалении данных: {e}")
finally:
    session.close()

# 6. Чтение после удаления
session = db_conn.get_session()
try:
    remaining_orders = session.query(Order).all()
    print(f"\n--- Оставшиеся заказы после удаления 'ORD-001' ---")
    for o in remaining_orders:
        print(o)
except Exception as e:
    print(f"Ошибка при чтении данных после удаления: {e}")
finally:
    session.close()

print("\n--- Демонстрация завершена ---")