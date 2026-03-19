# Importar librerías
from dash import Dash                 
from layout import serve_layout       
from callbacks import register_callbacks  

# Crear la aplicación Dash
app = Dash(__name__, suppress_callback_exceptions=True)

# Exponer el servidor 
server = app.server

# Asignar el layout a la app
app.layout = serve_layout

# Registrar todos los callbacks definidos en callbacks.py
register_callbacks(app)

# Ejecutar la aplicación en modo local
if __name__ == "__main__":
    app.run(debug=True)  