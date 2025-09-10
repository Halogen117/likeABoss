import dash
from augen.app.layouts.home import HomePageLayout

dash.register_page(__name__, path="/", order=0)

layout = HomePageLayout.get_layout()
