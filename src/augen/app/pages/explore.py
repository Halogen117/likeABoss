import dash
from augen.app.layouts.explore import ExplorePageLayout

dash.register_page(__name__, path="/explore")

layout = ExplorePageLayout.get_layout()
