# Importar librerías
import pandas as pd
import plotly.express as px
from dash import Input, Output, State
from auth import authenticate

# Cargar datos desde CSV (datos de partidos)
df = pd.read_csv("data/matchs_wyscout_2526.csv")

# Función que registra todos los callbacks de la app
def register_callbacks(app):

    # LOGIN
    @app.callback(
        Output('login-output', 'children'),  # Mensaje de salida (error o vacío)
        Output('login-page', 'style'),       # Mostrar/ocultar login
        Output('app-page', 'style'),         # Mostrar/ocultar app
        Input('login-btn', 'n_clicks'),      # Evento: click en botón
        State('username', 'value'),          # Valor del input usuario
        State('password', 'value')           # Valor del input contraseña
    )
    
    # Función auxiliar que permite el Login
    def login(n_clicks, username, password):
        
        # Solo se ejecuta si se ha hecho click
        if n_clicks:
            
            # Validar credenciales
            if authenticate(username, password):
                
                # Login correcto → ocultar login y mostrar app
                return "", {'display': 'none'}, {'display': 'block'}
            else:
                
                # Login incorrecto → mostrar error
                return "Credenciales incorrectas", {'display': 'block'}, {'display': 'none'}

        # Estado inicial → mostrar login, ocultar app
        return "", {'display': 'block'}, {'display': 'none'}


    # CARGAR EQUIPOS EN DROPDOWN 
    @app.callback(
        Output('team-dropdown', 'options'),  # Opciones del dropdown
        Input('app-page', 'style')           # Se activa cuando se muestra la app
    )
    
    # Función auxiliar que carga los equipos
    def load_teams(style):
        
        # Obtener equipos únicos (sin nulos)
        teams = df['Equipo'].dropna().unique()
        
        # Formato requerido por Dash: label/value
        return [{'label': team, 'value': team} for team in teams]


    # GRÁFICO xG vs GOLES 
    @app.callback(
        Output('xg-goals-graph', 'figure'),  # Gráfico de salida
        Input('team-dropdown', 'value')      # Equipo seleccionado
    )
    
    # Función auxiliar que carga el xg graph
    def update_xg_graph(team):
        
        # No mostrar nada si no hay equipo seleccionado
        if not team:
            return {}  
        
        # Filtrar datos por equipo
        filtered = df[df['Equipo'] == team]

        # Crear scatter plot (xG vs Goles)
        fig = px.scatter(
            filtered,
            x='xG',                      # Eje X: Expected Goals
            y='Goles',                   # Eje Y: Goles reales
            title=f"xG vs Goles - {team}",
            hover_data=['Partido']       # Info al pasar el ratón
        )

        return fig


    # GRÁFICO POSESIÓN vs PASES 
    @app.callback(
        Output('possession-pass-graph', 'figure'),  # Gráfico de salida
        Input('team-dropdown', 'value')             # Equipo seleccionado
    )
    
    # Función auxiliar que carga el possession graph
    def update_possession_graph(team):
        
        # No mostrar nada si no hay equipo seleccionado
        if not team:
            return {}  

        # Filtrar datos por equipo
        filtered = df[df['Equipo'] == team]

        # Crear scatter plot (posesión vs precisión de pase)
        fig = px.scatter(
            filtered,
            x='Posesión del balón, %',  # Eje X: posesión
            y='% Pases logrados',       # Eje Y: precisión de pase
            title=f"Posesión vs Precisión de pase - {team}",
            hover_data=['Partido']     # Info adicional
        )

        return fig