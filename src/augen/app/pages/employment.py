import dash
from augen.app.layouts.employment import EmploymentPageLayout

dash.register_page(__name__, path="/employment")

layout = EmploymentPageLayout.get_layout()
