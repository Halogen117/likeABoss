from augen.common.components import CommonLayouts


class TutorPageLayout:
    def __init__(self):
        pass

    @staticmethod
    def get_layout():
        return CommonLayouts.comming_soon(
            title="AI Tutor",
            description="AI Tutor chat interface",
        )
