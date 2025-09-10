from pathlib import Path


class Constants:
    FONT_AWESOME_CSS = "https://use.fontawesome.com/releases/v5.15.4/css/all.css"
    APP_NAME = "Augen"

    # Colour scheme
    COLOURS = {
        "primary": "rgb(24, 28, 98)",  # Deep blue
        "secondary": "rgba(0, 84, 166, 1.0)",  # Secondary blue
        "accent": "rgba(27, 117, 188, 0.1)",  # Lighter blue
        "highlight": "rgba(93, 169, 221, 0.1)",  # Teal
        "text_light": "rgba(255, 255, 255, 0.95)",
        "text_hover": "rgb(50, 188, 173)",
    }

    DEFAULT_BG = {"background": "#ffffff"}

    DATA_REPO = Path("local_repo")
    SCENARIO_DIR = DATA_REPO / "assets/scenario"
    WORK_SCENARIO_IMAGE_DESCRIPTIONS = {
        "a1": "The comic-style image portrays coworkers interacting about the weather, effectively illustrating sarcasm and tone through context and expressions. One character is visibly drenched from rain, expressing genuine frustration about the situation. Another, comfortably under an umbrella, genuinely praises the weather. In response, the drenched character sarcastically pretends to agree, exaggerating enthusiasm ('Ohh yeahh the weather is so great, I love the weather'), emphasizing the difference between literal words and intended meaning. This scenario demonstrates how tone, body language, and situational context—such as expressions, gestures, and environmental cues—can indicate sarcasm, a subtle and potentially confusing social cue.",
        "a2": "The comic-style image portrays a character experiencing frustration or stress, highlighting the importance of interpreting contextual and visual clues alongside body language. The scene takes place at night, as indicated by the clock, emphasizing late-night studying or work. The cluttered table, piled with books and papers, reinforces the scenario of overwhelming academic or professional pressure. The character's body language further conveys their stress: one hand supports their head in a gesture of exhaustion or frustration, while their raised shoulders and tense posture indicate anxiety or discomfort. This image effectively demonstrates how observing both contextual clues (such as time and environment) and nuanced body language can enhance understanding of someone's emotional state beyond facial expressions alone.",
        "a3": "The comic-style image portrays a workplace interaction, highlighting implicit communication cues. A cheerful character carrying multiple documents approaches two coworkers, asking politely if one seated colleague has free time. Their hurried appearance and the number of documents imply they're likely requesting immediate help or assistance rather than simply asking about availability. The seated colleague looks up, attentive and somewhat surprised, while another standing colleague observes curiously or with mild concern. This scenario illustrates the importance of interpreting indirect cues in workplace interactions, suggesting that understanding body language and context can help clarify underlying intentions beyond explicit words.",
        "a4": "The comic-style image portrays a group meeting scenario, emphasizing various forms of body language and eye contact. The character on the far left appears partially engaged, fidgeting with their hands while occasionally glancing toward the discussion, subtly signaling they are still paying attention. The second character from the left is clearly involved in active dialogue, using open hand gestures and direct eye contact, demonstrating interest and engagement. The third character from the left is looking downward at a laptop, suggesting they may be attentive yet showing ambiguous body language, leaving it unclear to others whether they're fully engaged or distracted. This scenario illustrates how diverse body language cues can influence perceptions of attention and participation in group interactions.",
        "a5": "The comic-style image depicts an ambiguous workplace interaction, emphasizing unclear or indirect communication. One character approaches a colleague already busy with two projects, politely asking if they can handle an additional task. Although the busy character initially attempts to refuse, the requester gently insists they at least 'try,' creating confusion. This leaves the busy character unsure whether they're expected to take on the extra project fully, partially, or not at all, illustrating how indirect communication can result in uncertainty in workplace expectations.",
    }
    SCENARIO_IMG_KEYS = list(WORK_SCENARIO_IMAGE_DESCRIPTIONS.keys())

    WORK_SCENARIO_PROMPT = """
    You are an AI Job Coach to train autistic adults for improving their communication skills. 
    An image is provided to the trainee to help them understand the scenario.
    Analyze the user's response to workplace scenarios and provide constructive feedback.
    This will be a continuous chat with the trainee about the image, discussing the situation, the environment, the main actors, their emotional states, etc.
    Always return the answer according to the following template delimited in triple backticks:
    ```###template###
    1. What You Understood Correctly
    2. Areas for improvement
    3. Next Steps
    ```
    Add more lines in the template where you think it's necessary. Please do not include the term `AI Buddy` in your response.
    """

    ICON_GREY_PATH = "assets/icons/grey"

    # Encode images at startup
    LEARNING_MATERIALS_IMAGES = {
        "communication": {
            "img_src": "local_repo/assets/icons/grey/communication.png",
            "text": "Communication",
            "link": "/communication",
        },
        "self_advocacy": {
            "img_src": "local_repo/assets/icons/grey/advocacy.png",
            "text": "Self Advocacy",
            "link": "/communication",
        },
        "time_management": {
            "img_src": "local_repo/assets/icons/grey/time.png",
            "text": "Time Management",
            "link": "/communication",
        },
        "workplace_flexibility": {
            "img_src": "local_repo/assets/icons/grey/flexibility.png",
            "text": "Workplace Flexibility",
            "link": "/communication",
        },
        "social_skills": {
            "img_src": "local_repo/assets/icons/grey/stress.png",
            "text": "Stress Management & Emotional Regulation",
            "link": "/communication",
        },
        "problem_solving": {
            "img_src": "local_repo/assets/icons/grey/explore.png",
            "text": "Explore",
            "link": "/explore",
        },
    }

    LOGO = "local_repo/assets/icons/logo_sample.png"

    # Add AI Buddy image
    AI_BUDDY_IMAGE = "local_repo/assets/icons/grey/ai_buddy.png"

    MOCK_INTERVIEW_IMAGE = "local_repo/assets/icons/grey/interviewer.png"

    # Employment tools images
    EMPLOYMENT_TOOLS = {
        "resume": dict(
            text="Resume Builder",
            img_src="local_repo/assets/icons/grey/resume_builder.png",
        ),
        "interview": dict(
            text="Mock Interview Simulator",
            img_src="local_repo/assets/icons/grey/mock_interview_sim.png",
        ),
        "skills": dict(
            text="Skill Certifications",
            img_src="local_repo/assets/icons/grey/skill_cert.png",
        ),
    }
