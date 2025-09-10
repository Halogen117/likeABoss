import argparse
import dash
import dash_bootstrap_components as dbc
from augen.app.layouts.app import AppLandingPageLayout
from augen.common.constants import Constants
from augen.common.css import CSSIndex
import os
from dotenv import load_dotenv

# Load environment variables at app startup
load_dotenv()


def create_app():
    """Create and configure the Dash application"""
    # Create custom theme with our colors
    CUSTOM_THEME = dbc.themes.BOOTSTRAP

    app = dash.Dash(
        __name__,
        external_stylesheets=[
            CUSTOM_THEME,
            Constants.FONT_AWESOME_CSS,
        ],
        title=Constants.APP_NAME,
        use_pages=True,
    )

    # Add custom CSS to override Bootstrap's default colors
    app.index_string = CSSIndex.get_index()
    app.layout = AppLandingPageLayout.get_layout()

    return app


def parse_args():
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--debug", action="store_true", help="Run the app in debug mode"
    )
    parser.add_argument(
        "--host", type=str, default="0.0.0.0", help="Host to run the server on"
    )
    parser.add_argument(
        "--port", type=int, default=8050, help="Port to run the server on"
    )
    return parser.parse_args()


def main():
    args = parse_args()
    app = create_app()
    app.run_server(debug=args.debug, host=args.host, port=args.port)


if __name__ == "__main__":
    main()
