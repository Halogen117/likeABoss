import dash
from augen.app.layouts.tutor import TutorPageLayout

dash.register_page(__name__, path="/tutor")

layout = TutorPageLayout.get_layout()
