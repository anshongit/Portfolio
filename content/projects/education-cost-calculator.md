**What it is.** A working Education Cost Calculator, deployed live on Streamlit Community Cloud with the source on GitHub.

**My role.** I led a team of 4: planned the work and built the app in Python and Streamlit.

**What it covers.**
- Estimates total education costs with interest accrued during the course and grace period.
- Calculates monthly EMI and checks affordability against expected starting salary.
- Visualizes the cost breakdown and loan balance, and provides a downloadable month-by-month repayment schedule.

**How it's organized.** User input and display live in `app.py`; the loan calculations live in a separate module, `loan_calc.py`. Keeping them apart makes the calculation logic easier to reuse and update.

**Tools.** Python, Streamlit, pandas, Git, GitHub, Streamlit Community Cloud, VS Code.