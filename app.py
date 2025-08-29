from flask import Flask, render_template, request, redirect, url_for, flash

app = Flask(__name__)
app.secret_key = 'mi_clave_secreta_123'

# Lista para almacenar los datos (simula una base de datos)
usuarios = [
    {'id': 1, 'email': 'juan@email.com', 'name': 'Juan Pérez', 'age': 30, 'country': 'España'},
    {'id': 2, 'email': 'maria@email.com', 'name': 'María García', 'age': 25, 'country': 'México'},
    {'id': 3, 'email': 'mario@email.com', 'name': 'Marío Grok', 'age': 52, 'country': 'USA'},
    {'id': 4, 'email': 'aria@email.com', 'name': 'aría', 'age': 20, 'country': 'Haiti'},
    {'id': 5, 'email': 'mar@email.com', 'name': 'Mar', 'age': 25, 'country': 'Curazao'},
]

# Contador para generar IDs únicos
next_id = 3


def obtener_usuario_por_id(user_id):
    """Busca un usuario por ID en la lista"""
    for usuario in usuarios:
        if usuario['id'] == user_id:
            return usuario
    return None



@app.route('/')
def index():
    """Página principal - Lista todos los usuarios"""
    return render_template('index.html', data=usuarios)




@app.route('/crear', methods=['GET', 'POST'])
def crear_usuario():
    """Crear un nuevo usuario"""
    global next_id
    
    if request.method == 'POST':
        # Obtener datos del formulario
        email = request.form.get('email', '').strip()
        name = request.form.get('name', '').strip()
        age = request.form.get('age', '').strip()
        country = request.form.get('country', '').strip()
        
        # Validación básica
        if not all([email, name, age, country]):
            flash('Todos los campos son obligatorios', 'error')
            return render_template('form.html', title='Crear Usuario', action='crear')
        
        try:
            age = int(age)
            if age < 0:
                raise ValueError
        except ValueError:
            flash('La edad debe ser un número válido', 'error')
            return render_template('form.html', title='Crear Usuario', action='crear')
        
        # Verificar si el email ya existe
        if any(u['email'] == email for u in usuarios):
            flash('El email ya está registrado', 'error')
            return render_template('form.html', title='Crear Usuario', action='crear')
        
        # Crear nuevo usuario
        nuevo_usuario = {
            'id': next_id,
            'email': email,
            'name': name,
            'age': age,
            'country': country
        }
        
        usuarios.append(nuevo_usuario)
        next_id += 1
        
        flash('Usuario creado exitosamente', 'success')
        return redirect(url_for('index'))
    
    return render_template('form.html', title='Crear Usuario', action='crear')



@app.route('/editar/<int:user_id>', methods=['GET', 'POST'])
def editar_usuario(user_id):
    """Editar un usuario existente"""
    usuario = obtener_usuario_por_id(user_id)
    
    if not usuario:
        flash('Usuario no encontrado', 'error')
        return redirect(url_for('index'))
    
    if request.method == 'POST':
        # Obtener datos del formulario
        email = request.form.get('email', '').strip()
        name = request.form.get('name', '').strip()
        age = request.form.get('age', '').strip()
        country = request.form.get('country', '').strip()
        
        # Validación básica
        if not all([email, name, age, country]):
            flash('Todos los campos son obligatorios', 'error')
            return render_template('form.html', title='Editar Usuario', action='editar', usuario=usuario)
        
        try:
            age = int(age)
            if age < 0:
                raise ValueError
        except ValueError:
            flash('La edad debe ser un número válido', 'error')
            return render_template('form.html', title='Editar Usuario', action='editar', usuario=usuario)
        
        # Verificar si el email ya existe (excepto el del usuario actual)
        if any(u['email'] == email and u['id'] != user_id for u in usuarios):
            flash('El email ya está registrado por otro usuario', 'error')
            return render_template('form.html', title='Editar Usuario', action='editar', usuario=usuario)
        
        # Actualizar usuario
        usuario['email'] = email
        usuario['name'] = name
        usuario['age'] = age
        usuario['country'] = country
        
        flash('Usuario actualizado exitosamente', 'success')
        return redirect(url_for('index'))
    
    return render_template('form.html', title='Editar Usuario', action='editar', usuario=usuario)



@app.route('/ver/<int:user_id>')
def ver_usuario(user_id):
    """Ver detalles de un usuario"""
    usuario = obtener_usuario_por_id(user_id)
    
    if not usuario:
        flash('Usuario no encontrado', 'error')
        return redirect(url_for('index'))
    
    return render_template('detalle.html', usuario=usuario)



@app.route('/eliminar/<int:user_id>')
def eliminar_usuario(user_id):
    """Eliminar un usuario"""
    usuario = obtener_usuario_por_id(user_id)
    
    if not usuario:
        flash('Usuario no encontrado', 'error')
        return redirect(url_for('index'))
    
    usuarios.remove(usuario)
    flash('Usuario eliminado exitosamente', 'success')
    return redirect(url_for('index'))



if __name__ == '__main__':
    app.run(debug=True)
