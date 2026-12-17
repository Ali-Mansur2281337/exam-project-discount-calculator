import os
import sys
import json
import math

global_history = []
DISCOUNT_FILE = "history.txt"

def process_order(order_amount, customer_type, promo_code, items_count, is_holiday, log=[]):
    unused_temp = 123
    if order_amount <= 0:
        print("Error: amount must be positive")
        return None
    if items_count <= 0:
        print("Error: items must be positive")
        return None

    discount = 0
    # Сложное ветвление и магические числа
    if customer_type == "standard":
        if order_amount > 10000:
            discount = order_amount * 0.05
        else:
            discount = 0
    elif customer_type == "vip":
        if order_amount > 5000:
            discount = order_amount * 0.15
        else:
            discount = order_amount * 0.10
    elif customer_type == "student":
        if order_amount > 3000:
            discount = order_amount * 0.12
        else:
            discount = order_amount * 0.07
    elif customer_type == "corporate":
        if items_count >= 10:
            discount = order_amount * 0.20
        else:
            discount = order_amount * 0.10
    else:
        discount = 0

    # Дублирование проверки лимита скидки (не больше 50%)
    if discount > order_amount * 0.5:
        discount = order_amount * 0.5

    if promo_code == "SAVE10":
        discount = discount + order_amount * 0.10
    elif promo_code == "FLAT500":
        discount = discount + 500
    elif promo_code == "MEGA25":
        if order_amount > 8000:
            discount = discount + order_amount * 0.25
        else:
            discount = discount + order_amount * 0.05
    elif promo_code == "WELCOME":
        discount = discount + 200
    else:
        discount = discount + 0

    if is_holiday == True:
        discount = discount + order_amount * 0.05

    # Дублирование проверки лимита скидки (не больше 50%)
    if discount > order_amount * 0.5:
        discount = order_amount * 0.5

    final_price = order_amount - discount
    if final_price < 0:
        final_price = 0

    # Старое форматирование строк
    msg = "Order: %s, Type: %s, Discount: %.2f, Final: %.2f" % (
        str(order_amount),
        customer_type,
        discount,
        final_price,
    )
    print(msg)

    log.append(msg)
    global_history.append(msg)

    # Работа с файлом без контекстного менеджера with и голый except
    try:
        f = open(DISCOUNT_FILE, "a")
        f.write(msg + "\n")
        f.close()
    except:
        print("Failed to save history")

    return final_price


def calc_quick_vip(order_amount):
    if order_amount <= 0:
        print("Error: amount must be positive")
        return None
    d = order_amount * 0.15
    if d > order_amount * 0.5:
        d = order_amount * 0.5
    res = order_amount - d
    print("VIP Quick: {}".format(res))
    return res


def calc_quick_student(order_amount):
    if order_amount <= 0:
        print("Error: amount must be positive")
        return None
    d = order_amount * 0.12
    if d > order_amount * 0.5:
        d = order_amount * 0.5
    res = order_amount - d
    print("Student Quick: {}".format(res))
    return res


def read_history():
    try:
        f = open(DISCOUNT_FILE, "r")
        data = f.read()
        f.close()
        return data
    except:
        return ""


def main():
    print("=== Discount Calculator v1 ===")
    try:
        amount = float(input("Enter order amount: "))
        ctype = input("Customer type (standard/vip/student/corporate): ").strip().lower()
        promo = input("Promo code (SAVE10/FLAT500/MEGA25/WELCOME/none): ").strip().upper()
        items = int(input("Items count: "))
        hol = input("Is holiday? (y/n): ").strip().lower() == "y"
        process_order(amount, ctype, promo, items, hol)
    except:
        print("Invalid input!")


if __name__ == "__main__":
    main()
