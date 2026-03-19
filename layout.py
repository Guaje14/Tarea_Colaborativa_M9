# Importar librerías
from dash import html, dcc  

# Función que define el layout de la aplicación
def serve_layout():
    
    # Contenedor principal de toda la app
    return html.Div([  
        
        # Componente para gestionar la URL (navegación interna)
        dcc.Location(id='url'),

        # LOGIN 
        html.Div(id='login-page', children=[  # Contenedor de la página de login
            
            html.H2("Login"),  # Título
            
            # Input para el usuario
            dcc.Input(id='username', placeholder='Usuario'),
            
            # Input para la contraseña (tipo password oculta el texto)
            dcc.Input(id='password', type='password', placeholder='Password'),
            
            # Botón para iniciar sesión
            html.Button('Entrar', id='login-btn'),
            
            # Div donde se mostrará el resultado del login (error o éxito)
            html.Div(id='login-output')
        ]),

        # APP 
        html.Div(
            id='app-page',
            
            # Oculta hasta que el login sea correcto
            style={'display': 'none'},  
            
            children=[
                
                # Título del dashboard
                html.H2("Dashboard de Rendimiento"),  

                # Dropdown para seleccionar equipo
                dcc.Dropdown(id='team-dropdown', placeholder="Selecciona equipo"),

                # Gráfico para comparar xG vs Goles
                dcc.Graph(id='xg-goals-graph'),

                # Gráfico para analizar posesión vs pases
                dcc.Graph(id='possession-pass-graph')
            ]
        )
    ])