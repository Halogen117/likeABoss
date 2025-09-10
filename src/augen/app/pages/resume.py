import dash
from augen.app.layouts.under_construction import UnderConstructionLayout

dash.register_page(__name__, path="/resume-builder")

layout = UnderConstructionLayout.get_layout("Resume Builder")
