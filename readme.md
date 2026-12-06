# Ansh Kumar | Portfolio

A personal portfolio built with Python and Streamlit to showcase my work across data analytics, application development, and UI/UX design.

**[View the portfolio](https://ansh-kumar.streamlit.app/)** · [GitHub](https://github.com/anshongit) · [LinkedIn](https://www.linkedin.com/in/ansh-kumar-9b9000303)

## About

I’m a B.Tech Computer Science and Engineering student interested in entry-level and internship opportunities in data analytics and data science. I work with Python, SQL, Tableau, Power BI, and Google BigQuery, and I’m building a foundation in machine learning with PyTorch. I also design in Figma and develop Android apps with Kotlin and Jetpack Compose.

## What’s in the portfolio

- **Projects:** summaries, tools, outcomes, and expanded project details.
- **Skills:** programming languages, data and analytics, AI and ML, development tools, design, and communication languages.
- **Credentials:** education and certifications.
- **Contact:** GitHub, LinkedIn, email, and a downloadable resume.
- **Responsive interface:** dark theme, custom styling, section navigation, and an animated data-analysis illustration.

Animation by <a href="https://creattie.com/lottie-animated-illustrations/item/data-analysis-8">Creattie</a>

## Selected projects

### Education Cost Calculator

I led a four-person team in building a live calculator for estimating education costs and student-loan repayment. It estimates costs including interest during study and the grace period, checks EMI affordability against an expected salary, visualizes costs and loan balance, and provides a month-by-month repayment schedule.

[Open the live app](https://anshongit-education-cost-calculator-app-dmuke2.streamlit.app/) · [View the source repository](https://github.com/anshongit/Education-Cost-Calculator)

![Education Cost Calculator showing cost estimates and loan affordability](assets/education-cost-calculator.png)

### Analytical User Dashboard

An interactive Tableau dashboard for exploring demographic and behavioral patterns across 51,000+ user records, with data preparation in Excel and SQL, filters, and drill-down charts.

### Customer Data Analysis

An end-to-end SQL analysis in Google BigQuery, examining approximately 50,000 customer records to surface useful patterns and insights.

### Shopping List App

A completed native Android shopping-list app, built with Kotlin and Jetpack Compose.

### Design projects

- [Travel Destinations Website](https://www.figma.com/design/Ws96oYHEuQ3HkTyhRut6Hb?node-id=0-1) — a multi-page travel website design.
- [Food App](https://www.figma.com/design/3HB7cFh7CK7Zl9W8eJWpmy?node-id=0-1) — an end-to-end food app interface.

## Repository guide

```text
.
├── .devcontainer/
│   └── devcontainer.json
├── .streamlit/
│   └── config.toml
├── assets/
│   ├── Ansh_Kumar_Resume_Data_Analytics.pdf
│   ├── data-analysis.json
│   ├── education-cost-calculator.png
│   └── style.css
├── content/
│   ├── about.md
│   └── projects/
│       ├── analytical-user-dashboard.md
│       ├── customer-data-analysis.md
│       ├── education-cost-calculator.md
│       ├── food-app.md
│       ├── shoppinglistapp.md
│       └── travel-destinations-website.md
├── app.py
├── data.py
├── readme.md
└── requirements.txt
```

### Updating portfolio content

- Edit personal details, project summaries, skills, metrics, certifications, and education in `data.py`.
- Edit the About section in `content/about.md` and the expanded project descriptions in `content/projects/`.
- Update visual styles in `assets/style.css` and the Streamlit theme in `.streamlit/config.toml`.
- `app.py` controls the page layout and rendering.

## Built with

- [Python](https://www.python.org/)
- [Streamlit](https://streamlit.io/)
- HTML and CSS for the portfolio presentation
- Streamlit Community Cloud for the featured Education Cost Calculator
