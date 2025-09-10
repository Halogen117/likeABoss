from augen.common.constants import Constants


class CSSIndex:
    def __init__(self):
        pass

    @staticmethod
    def get_index():
        return (
            """
    <!DOCTYPE html>
    <html>
        <head>
            {%metas%}
            <title>{%title%}</title>
            {%favicon%}
            {%css%}
            <style>
                .navbar {
                    background-color: """
            + Constants.COLOURS["primary"]
            + """ !important;
                }
                .navbar .nav-link {
                    color: """
            + Constants.COLOURS["text_light"]
            + """ !important;
                }
                .navbar .nav-link:hover {
                    color: """
            + Constants.COLOURS["highlight"]
            + """ !important;
                    background: rgba(255,255,255,0.1);
                    # border-radius: 4px;
                }
                .navbar-brand {
                    color: """
            + Constants.COLOURS["text_light"]
            + """ !important;
                }
                .navbar-brand:hover {
                    color: """
            + Constants.COLOURS["highlight"]
            + """ !important;
                }
            </style>
        </head>
        <body>
            {%app_entry%}
            <footer>
                {%config%}
                {%scripts%}
                {%renderer%}
            </footer>
        </body>
    </html>
    """
        )
