import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import plotly.express as px
from datetime import datetime, timedelta
import random
import io
import json
import os
from PIL import Image

# ========== НАСТРОЙКИ КОНДИТЕРСКОЙ ==========
SHOP_NAME = "Sweet Dreams Кондитерская"
SHOP_PHONE = "+7 995 905-76-94"
SHOP_ADDRESS = "г. Москва, ул. Сладкая, 15"
SHOP_HOURS = "Ежедневно 09:00 - 21:00"
INSTAGRAM = "@sweet_dreams"
SHOP_LOGO = "🧁"

# Файлы для хранения данных
ORDERS_FILE = "orders.json"
PRODUCTS_FILE = "products.json"

# ========== ЗАГРУЗКА И СОХРАНЕНИЕ ДАННЫХ ==========
def load_orders():
    if os.path.exists(ORDERS_FILE):
        with open(ORDERS_FILE, 'r', encoding='utf-8') as f:
            return json.load(f)
    return []

def save_orders(orders):
    with open(ORDERS_FILE, 'w', encoding='utf-8') as f:
        json.dump(orders, f, ensure_ascii=False, indent=2)

def load_products():
    if os.path.exists(PRODUCTS_FILE):
        with open(PRODUCTS_FILE, 'r', encoding='utf-8') as f:
            return json.load(f)
    # Каталог по умолчанию
    return {
        "Торты": [
            {"name": "Наполеон", "price": 2500, "weight": "1 кг", "popularity": 95, "image": "🎂"},
            {"name": "Медовик", "price": 2200, "weight": "1 кг", "popularity": 90, "image": "🍯"},
            {"name": "Красный бархат", "price": 2800, "weight": "1 кг", "popularity": 88, "image": "❤️"},
            {"name": "Прага", "price": 2600, "weight": "1 кг", "popularity": 85, "image": "🍫"},
        ],
        "Пирожные": [
            {"name": "Картошка", "price": 120, "weight": "100 г", "popularity": 98, "image": "🥔"},
            {"name": "Эклер", "price": 150, "weight": "120 г", "popularity": 95, "image": "🥐"},
            {"name": "Корзиночка", "price": 130, "weight": "90 г", "popularity": 90, "image": "🧺"},
        ],
        "Капкейки": [
            {"name": "Ванильный", "price": 200, "weight": "100 г", "popularity": 88, "image": "🧁"},
            {"name": "Шоколадный", "price": 220, "weight": "100 г", "popularity": 92, "image": "🍫"},
        ]
    }

def save_products(products):
    with open(PRODUCTS_FILE, 'w', encoding='utf-8') as f:
        json.dump(products, f, ensure_ascii=False, indent=2)

# ========== ГЕНЕРАЦИЯ ДАННЫХ О ПРОДАЖАХ ==========
@st.cache_data
def generate_sales_data():
    products_data = load_products()
    dates = [datetime(2024, 1, 1) + timedelta(days=i) for i in range(90)]
    data = []
    for date in dates:
        for category, items in products_data.items():
            for item in items:
                quantity = random.randint(1, 10) if random.random() > 0.3 else 0
                if quantity > 0:
                    revenue = quantity * item["price"]
                    data.append({
                        "Дата": date,
                        "Категория": category,
                        "Товар": item["name"],
                        "Количество": quantity,
                        "Выручка": revenue,
                        "Цена": item["price"]
                    })
    return pd.DataFrame(data)

# ========== КАЛЬКУЛЯТОР ТОРТА ==========
def cake_calculator():
    st.subheader("🎂 Калькулятор торта")
    
    col1, col2, col3 = st.columns(3)
    with col1:
        weight = st.number_input("Вес торта (кг)", min_value=0.5, max_value=10.0, value=1.0, step=0.5)
    with col2:
        complexity = st.selectbox("Сложность", ["Простой", "Средний", "Сложный"])
    with col3:
        filling = st.multiselect("Начинки", ["Крем", "Фрукты", "Ягоды", "Орехи", "Карамель"])
    
    base_price = 1500
    complexity_multiplier = {"Простой": 1, "Средний": 1.3, "Сложный": 1.7}
    filling_price = len(filling) * 200
    
    total_price = (base_price * weight * complexity_multiplier[complexity]) + filling_price
    
    st.info(f"💰 **Примерная стоимость торта: {total_price:,.0f} ₽**")
    
    return total_price

# ========== ГЛАВНАЯ СТРАНИЦА ==========
def main_page():
    st.markdown(f"<h1 style='text-align: center;'>{SHOP_LOGO} {SHOP_NAME} {SHOP_LOGO}</h1>", unsafe_allow_html=True)
    st.markdown("<p style='text-align: center; font-size: 20px;'>Домашние торты и десерты с любовью ❤️</p>", unsafe_allow_html=True)
    st.markdown("---")
    
    # Контакты
    col1, col2, col3, col4 = st.columns(4)
    col1.metric("📞 Телефон", SHOP_PHONE)
    col2.metric("📍 Адрес", SHOP_ADDRESS)
    col3.metric("🕒 Часы работы", SHOP_HOURS)
    col4.metric("📸 Instagram", INSTAGRAM)
    
    st.markdown("---")
    
    # О нас
    st.subheader("🍰 О нашей кондитерской")
    st.write("""
    **Sweet Dreams** — это домашняя кондитерская, где мы создаём десерты из натуральных ингредиентов.
    
    ✅ Только натуральные продукты  
    ✅ Индивидуальный дизайн под ваш заказ  
    ✅ Доставка по городу  
    ✅ Работаем с 2015 года  
    """)
    
    st.markdown("---")
    
    # Каталог
    st.subheader("🍰 Наш каталог")
    products_data = load_products()
    
    for category, items in products_data.items():
        st.markdown(f"### {category}")
        cols = st.columns(len(items))
        for idx, item in enumerate(items):
            with cols[idx]:
                st.markdown(f"""
                <div style='text-align: center; padding: 10px; border: 1px solid #ddd; border-radius: 10px; margin: 5px;'>
                    <div style='font-size: 40px;'>{item['image']}</div>
                    <h4>{item['name']}</h4>
                    <p>{item['weight']}</p>
                    <p style='color: #FF6B6B; font-size: 20px;'>{item['price']:,} ₽</p>
                </div>
                """, unsafe_allow_html=True)
        st.markdown("---")
    
    # Калькулятор
    cake_calculator()
    
    # Форма заказа
    st.subheader("📝 Сделать заказ")
    with st.form("order_form"):
        col1, col2 = st.columns(2)
        with col1:
            customer_name = st.text_input("Ваше имя*")
            customer_phone = st.text_input("Телефон*")
        with col2:
            cake_choice = st.selectbox("Выберите торт", ["Свой рецепт"] + [item["name"] for category in products_data.values() for item in category])
            delivery_date = st.date_input("Дата доставки", datetime.now() + timedelta(days=3))
        
        comment = st.text_area("Пожелания к заказу", placeholder="Напишите, какой торт вы хотите, предпочтения по дизайну, аллергии...")
        
        submitted = st.form_submit_button("📞 Отправить заказ")
        
        if submitted:
            if customer_name and customer_phone:
                new_order = {
                    "id": len(load_orders()) + 1,
                    "date": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                    "customer_name": customer_name,
                    "customer_phone": customer_phone,
                    "cake": cake_choice,
                    "delivery_date": delivery_date.strftime("%Y-%m-%d"),
                    "comment": comment,
                    "status": "🆕 Новый",
                    "total": cake_calculator() if cake_choice == "Свой рецепт" else None
                }
                orders = load_orders()
                orders.append(new_order)
                save_orders(orders)
                st.success(f"✅ Спасибо, {customer_name}! Ваш заказ принят. Мы свяжемся с вами в ближайшее время.")
                st.balloons()
            else:
                st.error("Пожалуйста, заполните имя и телефон")

# ========== АДМИН-ПАНЕЛЬ ==========
def admin_panel():
    st.title("🔐 Админ-панель")
    
    # Простая авторизация
    if 'admin_logged_in' not in st.session_state:
        st.session_state.admin_logged_in = False
    
    if not st.session_state.admin_logged_in:
        password = st.text_input("Введите пароль администратора", type="password")
        if st.button("Войти"):
            if password == "admin123":  # Смените на свой пароль
                st.session_state.admin_logged_in = True
                st.rerun()
            else:
                st.error("Неверный пароль")
        return
    
    st.success("Добро пожаловать в админ-панель!")
    
    tab1, tab2, tab3, tab4 = st.tabs(["📋 Заказы", "🍰 Товары", "📊 Аналитика", "⚙️ Настройки"])
    
    # Вкладка "Заказы"
    with tab1:
        st.subheader("Управление заказами")
        orders = load_orders()
        
        if not orders:
            st.info("Нет заказов")
        else:
            for order in orders:
                with st.expander(f"Заказ #{order['id']} - {order['customer_name']} - {order['status']}"):
                    col1, col2 = st.columns(2)
                    with col1:
                        st.write(f"📞 Телефон: {order['customer_phone']}")
                        st.write(f"🎂 Торт: {order['cake']}")
                        st.write(f"📅 Дата заказа: {order['date']}")
                    with col2:
                        st.write(f"🚚 Доставка: {order['delivery_date']}")
                        st.write(f"💬 Пожелания: {order['comment']}")
                        new_status = st.selectbox(
                            "Статус",
                            ["🆕 Новый", "👩‍🍳 Готовится", "🚚 В доставке", "✅ Доставлен", "❌ Отменён"],
                            index=["🆕 Новый", "👩‍🍳 Готовится", "🚚 В доставке", "✅ Доставлен", "❌ Отменён"].index(order['status']),
                            key=f"status_{order['id']}"
                        )
                        if new_status != order['status']:
                            order['status'] = new_status
                            save_orders(orders)
                            st.rerun()
    
    # Вкладка "Товары"
    with tab2:
        st.subheader("Управление каталогом")
        products_data = load_products()
        
        for category in list(products_data.keys()):
            st.markdown(f"### {category}")
            for idx, item in enumerate(products_data[category]):
                col1, col2, col3, col4, col5 = st.columns([2, 2, 1, 1, 1])
                with col1:
                    new_name = st.text_input("Название", item["name"], key=f"name_{category}_{idx}")
                with col2:
                    new_price = st.number_input("Цена", item["price"], key=f"price_{category}_{idx}")
                with col3:
                    new_weight = st.text_input("Вес", item["weight"], key=f"weight_{category}_{idx}")
                with col4:
                    new_image = st.text_input("Эмодзи", item["image"], key=f"image_{category}_{idx}")
                with col5:
                    if st.button("❌", key=f"del_{category}_{idx}"):
                        products_data[category].pop(idx)
                        save_products(products_data)
                        st.rerun()
                
                if new_name != item["name"] or new_price != item["price"] or new_weight != item["weight"] or new_image != item["image"]:
                    item["name"] = new_name
                    item["price"] = new_price
                    item["weight"] = new_weight
                    item["image"] = new_image
                    save_products(products_data)
            
            if st.button(f"➕ Добавить в {category}", key=f"add_{category}"):
                products_data[category].append({"name": "Новый товар", "price": 100, "weight": "100 г", "image": "🍰"})
                save_products(products_data)
                st.rerun()
    
    # Вкладка "Аналитика"
    with tab3:
        st.subheader("Анализ продаж")
        df = generate_sales_data()
        
        if df.empty:
            st.warning("Нет данных")
        else:
            col1, col2 = st.columns(2)
            with col1:
                st.metric("Общая выручка", f"{df['Выручка'].sum():,.0f} ₽")
            with col2:
                st.metric("Всего заказов", len(df))
            
            fig, ax = plt.subplots()
            df.groupby("Категория")["Выручка"].sum().plot(kind="bar", ax=ax, color="#FF6B6B")
            ax.set_title("Выручка по категориям")
            st.pyplot(fig)
    
    # Вкладка "Настройки"
    with tab4:
        st.subheader("Настройки магазина")
        new_phone = st.text_input("Телефон", SHOP_PHONE)
        new_address = st.text_input("Адрес", SHOP_ADDRESS)
        new_hours = st.text_input("Часы работы", SHOP_HOURS)
        
        if st.button("Сохранить настройки"):
            st.success("Настройки сохранены!")
            st.rerun()

# ========== СТРАНИЦА ЗАКАЗОВ КЛИЕНТА ==========
def my_orders_page():
    st.title("📋 Мои заказы")
    
    phone = st.text_input("Введите ваш телефон, чтобы посмотреть заказы")
    
    if phone:
        orders = load_orders()
        my_orders = [o for o in orders if o.get("customer_phone") == phone]
        
        if not my_orders:
            st.info("У вас нет заказов")
        else:
            for order in my_orders:
                with st.expander(f"Заказ #{order['id']} - {order['date']}"):
                    st.write(f"🎂 Торт: {order['cake']}")
                    st.write(f"📅 Доставка: {order['delivery_date']}")
                    st.write(f"📝 Пожелания: {order['comment']}")
                    st.write(f"📊 Статус: {order['status']}")

# ========== КОНТАКТЫ ==========
def contacts_page():
    st.title("📞 Контакты")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("Свяжитесь с нами")
        st.write(f"📞 **Телефон:** {SHOP_PHONE}")
        st.write(f"📧 **Email:** sweet@dreams.ru")
        st.write(f"📍 **Адрес:** {SHOP_ADDRESS}")
        st.write(f"🕒 **Часы работы:** {SHOP_HOURS}")
        st.write(f"📸 **Instagram:** {INSTAGRAM}")
    
    with col2:
        st.subheader("Схема проезда")
        st.map(pd.DataFrame({'lat': [55.751244], 'lon': [37.618423]}))
    
    st.markdown("---")
    st.subheader("✉️ Напишите нам")
    with st.form("feedback_form"):
        name = st.text_input("Ваше имя")
        email = st.text_input("Email")
        message = st.text_area("Сообщение")
        if st.form_submit_button("Отправить"):
            st.success("Спасибо! Мы ответим вам в ближайшее время.")

# ========== НАВИГАЦИЯ ==========
def main():
    st.set_page_config(
        page_title="Sweet Dreams - Кондитерская",
        page_icon="🧁",
        layout="wide",
        initial_sidebar_state="expanded"
    )
    
    # Боковое меню
    st.sidebar.markdown(f"# {SHOP_LOGO} {SHOP_NAME}")
    st.sidebar.markdown("---")
    
    menu = st.sidebar.radio(
        "📋 Меню",
        ["🏠 Главная", "🍰 Каталог", "📋 Мои заказы", "📞 Контакты", "🔐 Админ-панель"]
    )
    
    st.sidebar.markdown("---")
    st.sidebar.markdown(f"""
    **🕒 Часы работы:**  
    {SHOP_HOURS}
    
    **📞 Заказ по телефону:**  
    {SHOP_PHONE}
    
    **🚚 Доставка:**  
    Бесплатно от 3000 ₽
    """)
    
    if menu == "🏠 Главная":
        main_page()
    elif menu == "🍰 Каталог":
        main_page()
    elif menu == "📋 Мои заказы":
        my_orders_page()
    elif menu == "📞 Контакты":
        contacts_page()
    elif menu == "🔐 Админ-панель":
        admin_panel()

if __name__ == "__main__":
    main()