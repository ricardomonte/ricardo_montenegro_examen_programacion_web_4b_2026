from app.users import USUARIOS_PREDEFINIDOS

def raw_total_pay(cantidad_tarros):
    return 9000 * cantidad_tarros

def calculate_discount(edad, total_to_pay):
    if edad >= 18 and edad <= 30:
        return total_to_pay * 0.15
    elif edad > 30:
        return total_to_pay * 0.25
    else:
        return 0

def calculate_price(discount, total_to_pay):
    return total_to_pay - discount

def check_users(username,  password):
    user_data = USUARIOS_PREDEFINIDOS.get(username)
    if  user_data and user_data['password']== password:
        menssage = f"Bienvenido {user_data['role']} {username}"
    else:
        menssage = "Usuario o contrasena incorrectos"
    return menssage