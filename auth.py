# Credenciales válidas (usuario y contraseña)
VALID_USERNAME = "admin"   # Usuario permitido para acceder
VALID_PASSWORD = "1234"    # Contraseña asociada al usuario

# Función para autenticar usuarios
def authenticate(username, password):
    # Compara las credenciales introducidas con las válidas
    return username == VALID_USERNAME and password == VALID_PASSWORD