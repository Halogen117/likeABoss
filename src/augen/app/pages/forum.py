import dash
from augen.app.layouts.forum import ForumPageLayout

dash.register_page(__name__, path="/forum")

layout = ForumPageLayout.get_layout()
