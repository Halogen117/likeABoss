import dash
from augen.app.layouts.settings import SettingsPageLayout

dash.register_page(__name__, path="/settings")

layout = SettingsPageLayout.get_layout()
