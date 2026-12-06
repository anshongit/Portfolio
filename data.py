"""All portfolio facts live here. Remember: Edit this file (and the .md files in content/) -- not app.py."""

PROFILE = {
    "name": "Ansh Kumar",
    "role": "B.Tech CSE student, Haridwar",
    "headline": "Data analytics student building dashboards and tools people can act on.",
    "aspiration": "Aspiring Data Analyst & AI Engineer...",
    "bio": "I clean and analyze data with Python, SQL and Tableau, then design the interface so the result is easy to read. Currently building my machine learning foundation with PyTorch.",
    "location": "Haridwar, Uttarakhand, India",
    "email": "anshkumar8041@gmail.com",
    "linkedin": "https://www.linkedin.com/in/ansh-kumar-9b9000303",
    "github": "https://github.com/anshongit",
    "show_phone": False,
    # "phone": "",
}

# URLs into live / repo to show the Live Demo / GitHub buttons.
PROJECTS = [
    {
        "slug": "education-cost-calculator", "title": "Education Cost Calculator",
        "period": "Nov 2026", "metric": "Team Lead · Live",
        "problem": "Estimating what an education costs and how a loan for it is repaid is hard to do by hand.",
        "result": "A live Streamlit app, led by me, with the loan logic kept separate from the interface so it is easy to update.",
        "stack": ["Python", "Streamlit", "Git", "GitHub"],
        "highlights": [
            "Includes course and grace-period interest in the estimated total education cost.",
            "Checks monthly EMI against expected starting salary and surfaces affordability warnings.",
            "Visualizes the cost breakdown and loan balance, with a month-by-month CSV schedule.",
        ],
        "preview": "assets/education-cost-calculator.png",
        "live": "https://anshongit-education-cost-calculator-app-dmuke2.streamlit.app/",
        "repo": "https://github.com/anshongit/Education-Cost-Calculator",
    },
    {
        "slug": "analytical-user-dashboard", "title": "Analytical User Dashboard",
        "period": "Apr 2026", "metric": "51,000+ records",
        "problem": "A large set of raw user records was hard for teams to explore.",
        "result": "An interactive Tableau dashboard with filters and drill-downs that surfaces demographic and behavioral patterns.",
        "stack": ["Tableau", "Excel", "SQL"], "live": "", "repo": "",
    },
    {
        "slug": "customer-data-analysis", "title": "Customer Data Analysis",
        "period": "Aug 2026", "metric": "50,000+ records",
        "problem": "Customer data was available, but the business patterns within it were not easy to discover.",
        "result": "Completed an end-to-end SQL analysis in Google BigQuery to extract customer insights.",
        "stack": ["Google BigQuery", "SQL"], "live": "", "repo": "",
    },
    {
        "slug": "shoppinglistapp", "title": "Shopping List App",
        "period": "2026", "metric": "Completed",
        "problem": "Keeping a shopping list on your phone.",
        "result": "A complete native Android app, designed and built end to end.",
        "stack": ["Kotlin", "Jetpack Compose"], "live": "", "repo": "",
    },
    {
        "slug": "travel-destinations-website", "title": "Travel Destinations Website",
        "period": "May 2026", "metric": "Figma design",
        "problem": "Helping visitors browse and explore travel destinations online.",
        "result": "A multi-page website design created in Figma using modern UI/UX principles.",
        "stack": ["Figma", "UI/UX"],
        "design": "https://www.figma.com/design/Ws96oYHEuQ3HkTyhRut6Hb?node-id=0-1",
        "live": "", "repo": "",
    },
    {
        "slug": "food-app", "title": "Food App",
        "period": "UI/UX design", "metric": "Figma design",
        "problem": "Giving users a clear and easy way to use a food app.",
        "result": "An app interface designed end to end in Figma.",
        "stack": ["Figma", "UI/UX"],
        "design": "https://www.figma.com/design/3HB7cFh7CK7Zl9W8eJWpmy?node-id=0-1",
        "live": "", "repo": "",
    },
]

SKILLS = {
    "Programming Languages": [
        "Python",
        "Kotlin",
    ],
    "Data & Analytics": [
        "Pandas",
        "NumPy",
        "SQL",
        "Google BigQuery",
        "Power BI",
        "Tableau",
        "Excel",
        "Data Visualization",
    ],
    "AI & ML": [
        "PyTorch (foundation)",
        "Claude Code (via Ollama)",
        "AI/ML course (in progress)",
    ],
    "Tools & Development": [
        "Streamlit",
        "Jupyter",
        "Google Colab",
        "Git",
        "GitHub",
        "VS Code",
        "Android Studio",
        "Jetpack Compose",
    ],
    "Design & Professional": [
        "Figma",
        "UI/UX Design",
        "Prototyping",
        "Team Leadership",
        "Communication",
    ],
    "Communication Languages": ["English (Advanced)", "Hindi (Proficient)"],
}

METRICS = [
    ("51,000+", "user records analyzed"),
    ("8", "certifications earned"),
    ("4", "person team led"),
    ("Live", "app on Streamlit Cloud"),
]

CERTS = [
    ("Master Figma: The Ultimate UI/UX Design Tool", "Physics Wallah", "May 2026"),
    ("Basics of Data Analytics", "Physics Wallah x Microsoft", "Apr 2026"),
    ("User Experience", "FutureLearn x Accenture", "Jun 2025"),
    ("Learn Python By Coding: 10 Projects", "Udemy", "Feb 2025"),
    ("Data Analysis in Power BI with ChatGPT", "365 Data Science", "Nov 2024"),
    ("Introduction to Data and Data Science", "365 Data Science", "Nov 2024"),
    ("Digital Body Language", "LinkedIn Learning", "Nov 2024"),
    ("UI/UX Design Mastery: From Wireframe to CRED Clone", "Physics Wallah", "July 2025"),
]

EDUCATION = [
    ("B.Tech in Computer Science and Engineering", "Phonics Group of Institutions (VMSBUTU)", "Aug 2023 - Expected 2027"),
    ("Higher and Senior Secondary, Science", "Holy Ganges Public School", "Apr 2017 - Jun 2023"),
]