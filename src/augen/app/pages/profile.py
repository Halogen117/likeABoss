import dash
from augen.app.layouts.profile import ProfilePageLayout

dash.register_page(__name__, path="/profile")

layout = ProfilePageLayout.get_layout()
