from dash import callback, Input, Output
import dash


@callback(
    Output("_pages_location", "pathname"),
    Input("logout-button", "n_clicks"),
    prevent_initial_call=True,
)
def handle_logout(n_clicks):
    if n_clicks:
        return "/"
    return dash.no_update
