import dash
from augen.app.layouts.progress import ProgressPageLayout

dash.register_page(__name__, path="/progress")

layout = ProgressPageLayout.get_layout()
