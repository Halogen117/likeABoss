import dash
from augen.app.layouts.under_construction import UnderConstructionLayout

dash.register_page(__name__, path="/skill-certifications")

layout = UnderConstructionLayout.get_layout("Skill Certifications")
