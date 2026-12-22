import pandas as pd
import plotly.express as px
from dash import Dash, dcc, html, Input, Output
from pathlib import Path

df = pd.read_csv(Path(__file__).parent / "data.csv")

app = Dash(__name__)
server = app.server  # only needed if you deploy later

app.layout = html.Div([
    html.H2("Flight data explorer"),
    dcc.Dropdown(df["run"].unique().tolist(), [df["run"].iloc[0]], multi=True, id="run"),
    dcc.Dropdown(["CL", "CD", "LD"], "CL", id="coef"),  # replace with your column names
    dcc.Graph(id="plot"),
])

@app.callback(Output("plot", "figure"), Input("run", "value"), Input("coef", "value"))
def update(runs, coef):
    sub = df[df["run"].isin(runs or [])]
    return px.line(sub, x="alpha", y=coef, color="run", markers=True)

if __name__ == "__main__":
    app.run(debug=True)