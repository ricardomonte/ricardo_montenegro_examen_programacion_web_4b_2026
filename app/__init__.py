from flask import Flask, render_template, request, redirect, url_for
from app.utils import raw_total_pay, calculate_discount, calculate_price, check_users

def create_app():
    app = Flask(__name__)
    app.secret_key = 'examen'

    @app.route('/')
    def index():
        return render_template('index.html')

    @app.route('/handle_buttons')
    def handle_buttons():
        opcion = request.args.get('opcion')

        if opcion == '1':
            return redirect(url_for('ejercicio_1'))
        else:
            return redirect(url_for('ejercicio_2'))

    @app.route('/ejercicio_1', methods=['GET', 'POST'])
    def ejercicio_1():
        actual_field = ""
        fields = [
            {'name': 'nombre', 'label': 'Ingresa tu nombre'},
            {'name': 'edad', 'label': 'Ingresa tu edad'},
            {'name': 'tarros', 'label': 'Ingresa cantidad de tarros de pintura a comprar'}
        ]
        result = None
        warning_msn = None
        form_data = {"nombre": "", "edad": "", "tarros": ""}
        if request.method == "POST":
            form_data["nombre"] = request.form.get("nombre", "")
            form_data["edad"] = request.form.get("edad", "")
            form_data["tarros"] = request.form.get("tarros", "")
            try:
                name = form_data['nombre']
                actual_field = "edad"
                age = int(form_data["edad"])
                actual_field = "tarros"
                quantity_cans = int(form_data['tarros'])
                if age < 0:
                    warning_msn = {
                        'type': 'warning_msn',
                        'msn': 'Advertencia, la edad debe ser un valor positivo' 
                    }
                elif quantity_cans < 0:
                    warning_msn = {
                        'type': 'warning_msn',
                        'msn': 'Advertencia, la cantidad de tarros de pintura debe ser un valor mayor a 0'
                    }
                elif not name.isalpha():
                    warning_msn = {
                        'type': 'warning_msn',
                        'msn': 'Advertencia, el name debe incluir solo letras'
                    }
                else:
                    raw_total = raw_total_pay(quantity_cans)
                    amount_discount = calculate_discount(age, raw_total)
                    total = calculate_price(amount_discount, raw_total)
                    result ={
                        "name": name,
                        "raw": raw_total,
                        "discount": amount_discount,
                        "total": total
                        }
            except ValueError:
                message = 'La edad debe ser un valor numerico entero' if actual_field == "edad" else 'La cantidad de tarros de pintura debe ser un valor entero'
                warning_msn = {
                    'type': 'error_msn',
                    'msn': message
                }
        return render_template(
            "form_ejercicio1.html",
            action_url=url_for('ejercicio_1'),
            fields = fields,
            result= result,
            form_data=form_data,
            warning_msn=warning_msn
        )

    @app.route('/ejercicio_2', methods=['GET', 'POST'])
    def ejercicio_2():
        fields = [
            {'name': 'usuario', 'label': 'Ingresa tu nombre', 'type': 'text'},
            {'name': 'password', 'label': 'Ingresa tu contrasena', 'type': 'password'},
        ]
        result = None
        form_data = {'usuario': '', 'password': ''}
        if request.method == "POST":
            form_data["usuario"] = request.form.get("usuario", "")
            form_data["password"] = request.form.get("password", "")
            result = {"message": check_users(form_data["usuario"], form_data["password"])}
        return render_template(
            "form_ejercicio2.html",
            action_url=url_for('ejercicio_2'),
            fields = fields,
            result=result,
            form_data=form_data)

    return app
