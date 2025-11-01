import random

def get_random_template():
    """Returns natural Arabic content starters that emphasize all keywords."""
    templates = [
        # Templates that naturally incorporate all 3 keywords
        "في سياق الحديث عن [K1] و [K2] و [K3]، نجد أن",
        "من خلال ملاحظة تأثير [K1] و [K2] و [K3] في حياتنا،",
        "لطالما شكلت [K1] و [K2] و [K3] عناصر أساسية في",
        "في عالمنا المعاصر، تمثل [K1] و [K2] و [K3] ركائز مهمة ل",
        "من وجهة نظري، فإن [K1] و [K2] و [K3] يساهمون بشكل كبير في",
        "عبر التاريخ، لعبت [K1] و [K2] و [K3] أدواراً محورية في",
        "في تجربتي الشخصية مع [K1] و [K2] و [K3]، لاحظت أن",
        "بدون شك، يشكل [K1] و [K2] و [K3] مثلثاً مهماً ل",
        "في ظل التطورات الحالية، أصبح [K1] و [K2] و [K3] عناصر حيوية ل",
        "من المنظور العملي، نرى أن [K1] و [K2] و [K3] يعززون",
        # NEW: Templates that spread keywords across multiple parts
        "يرتبط [K1] ارتباطاً وثيقاً بـ [K2] و [K3] من حيث",
        "عندما نتحدث عن [K1]، لا يمكننا إغفال دور [K2] و [K3] في",
        "تشكل [K1] مع [K2] و [K3] منظومة متكاملة تؤثر في",
        "يعتبر [K1] من أهم العوامل التي تعزز [K2] و [K3] بشكل",
        "تلعب [K1] و [K2] و [K3] أدواراً متكاملة في",
    ]
    return random.choice(templates)

def construct_prompt(keywords):
    """
    Constructs natural Arabic prompts that START paragraphs.
    IMPROVED: Better keyword emphasis for coverage.
    """
    if len(keywords) != 3:
        raise ValueError("Exactly 3 keywords are required.")

    template = get_random_template()
    prompt = template.replace("[K1]", keywords[0])
    prompt = prompt.replace("[K2]", keywords[1])
    prompt = prompt.replace("[K3]", keywords[2])

    # Add subtle emphasis at the end to encourage keyword usage
    # But keep it natural, not instructional
    emphasis_suffixes = [
        f" حيث يتجلى أثر {keywords[0]} و {keywords[1]} و {keywords[2]} بشكل واضح.",
        f" مما يبرز أهمية {keywords[0]} و {keywords[1]} و {keywords[2]}.",
        f" و هذا يظهر مدى الترابط بين {keywords[0]} و {keywords[1]} و {keywords[2]}.",
    ]
    
    # Sometimes add emphasis (60% chance)
    if random.random() > 0.4:
        prompt += random.choice(emphasis_suffixes)
    
    return prompt