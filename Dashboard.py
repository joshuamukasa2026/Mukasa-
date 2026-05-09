import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px

# Page configuration
st.set_page_config(page_title="Jawabu University Dashboard", layout="wide")

# Dashboard title
st.title("🎓 Jawabu University Dashboard")
st.markdown("#### Academic Performance | Enrollment Trends | 2023 – 2025")
st.markdown("---")

# Load data
@st.cache_data
def load_data():
    np.random.seed(42)
    
    # Schools/Departments
    schools = [
        "Business School",
        "School of Engineering", 
        "School of Computing",
        "School of Law",
        "School of Health Sciences",
        "School of Education",
        "School of Humanities"
    ]
    
    years = [2023, 2024, 2025]
    
    data = []
    
    for year in years:
        growth = 1 + (year - 2023) * 0.10  # 10% annual growth
        
        for school in schools:
            # Student enrollment
            if school in ["Business School", "School of Computing"]:
                students = int(1500 * growth * np.random.uniform(0.9, 1.1))
            elif school in ["School of Health Sciences", "School of Engineering"]:
                students = int(1000 * growth * np.random.uniform(0.9, 1.1))
            else:
                students = int(600 * growth * np.random.uniform(0.9, 1.1))
            
            # Completion rate
            if school in ["Business School", "School of Computing"]:
                completion = np.random.uniform(82, 92) + (year - 2023) * 1.5
            elif school in ["School of Health Sciences"]:
                completion = np.random.uniform(85, 94) + (year - 2023) * 1.2
            else:
                completion = np.random.uniform(75, 88) + (year - 2023) * 2
            
            completion = min(completion, 96)
            
            # Graduates
            graduates = int(students * np.random.uniform(0.22, 0.28))
            
            # Employment rate after graduation
            employment = np.random.uniform(65, 85) + (year - 2023) * 3
            
            # Learning mode
            if year == 2023:
                mode = np.random.choice(["Physical", "Online", "Blended"], p=[0.75, 0.10, 0.15])
            elif year == 2024:
                mode = np.random.choice(["Physical", "Online", "Blended"], p=[0.60, 0.20, 0.20])
            else:
                mode = np.random.choice(["Physical", "Online", "Blended"], p=[0.50, 0.25, 0.25])
            
            data.append({
                "Year": year,
                "School": school,
                "Enrollment": students,
                "Graduates": graduates,
                "Completion_Rate": round(completion, 1),
                "Employment_Rate": round(employment, 1),
                "Learning_Mode": mode
            })
    
    return pd.DataFrame(data)

# Financial data
@st.cache_data
def load_financial_data():
    years = [2023, 2024, 2025]
    
    data = []
    
    for year in years:
        growth = 1 + (year - 2023) * 0.11
        
        # Revenue (KES Millions)
        tuition = 500 * growth
        grants = 80 * growth
        donations = 30 * growth
        other = 20 * growth
        total_revenue = tuition + grants + donations + other
        
        # Expenses
        salaries = 300 * growth
        operations = 100 * growth
        infrastructure = 70 * growth
        research = 40 * growth
        total_expenses = salaries + operations + infrastructure + research
        
        profit = total_revenue - total_expenses
        
        data.append({
            "Year": year,
            "Tuition_Revenue": round(tuition, 1),
            "Research_Grants": round(grants, 1),
            "Donations": round(donations, 1),
            "Other_Income": round(other, 1),
            "Total_Revenue": round(total_revenue, 1),
            "Salaries": round(salaries, 1),
            "Operations": round(operations, 1),
            "Infrastructure": round(infrastructure, 1),
            "Research": round(research, 1),
            "Total_Expenses": round(total_expenses, 1),
            "Net_Profit": round(profit, 1)
        })
    
    return pd.DataFrame(data)

# Load data
df = load_data()
df_finance = load_financial_data()

# Sidebar Filters
st.sidebar.header("🔍 Filter Dashboard")

years = st.sidebar.multiselect("Select Year(s)", df["Year"].unique(), default=[2023, 2024, 2025])
df_filtered = df[df["Year"].isin(years)]

schools = st.sidebar.multiselect("Select School(s)", df["School"].unique(), default=df["School"].unique())
df_filtered = df_filtered[df_filtered["School"].isin(schools)]

mode = st.sidebar.multiselect("Select Learning Mode", df["Learning_Mode"].unique(), default=df["Learning_Mode"].unique())
df_filtered = df_filtered[df_filtered["Learning_Mode"].isin(mode)]

# Key Metrics
st.header("📊 University Overview")

col1, col2, col3, col4, col5 = st.columns(5)

total_enrollment = df_filtered["Enrollment"].sum()
total_graduates = df_filtered["Graduates"].sum()
avg_completion = df_filtered["Completion_Rate"].mean()
avg_employment = df_filtered["Employment_Rate"].mean()
total_revenue = df_finance[df_finance["Year"].isin(years)]["Total_Revenue"].sum()

with col1:
    st.metric("👨‍🎓 Total Enrollment", f"{total_enrollment:,}")
with col2:
    st.metric("🎓 Total Graduates", f"{total_graduates:,}")
with col3:
    st.metric("📈 Completion Rate", f"{avg_completion:.1f}%")
with col4:
    st.metric("💼 Employment Rate", f"{avg_employment:.1f}%")
with col5:
    st.metric("💰 Revenue", f"KES {total_revenue:.0f}M")

st.markdown("---")

# Tabs
tab1, tab2, tab3, tab4 = st.tabs(["📚 Academic Performance", "👥 Enrollment", "💰 Financials", "📊 Insights"])

# ==============================
# TAB 1: Academic Performance
# ==============================
with tab1:
    st.subheader("Completion Rate by School")
    
    completion_data = df_filtered.groupby(["Year", "School"])["Completion_Rate"].mean().reset_index()
    
    fig1 = px.bar(
        completion_data,
        x="School",
        y="Completion_Rate",
        color="Year",
        title="Completion Rate by School (%)",
        barmode="group",
        text_auto=True
    )
    st.plotly_chart(fig1, use_container_width=True)
    
    col1, col2 = st.columns(2)
    
    with col1:
        # Employment rate
        employment_data = df_filtered.groupby(["Year", "School"])["Employment_Rate"].mean().reset_index()
        
        fig2 = px.line(
            employment_data,
            x="Year",
            y="Employment_Rate",
            color="School",
            title="Graduate Employment Rate Trend",
            markers=True
        )
        st.plotly_chart(fig2, use_container_width=True)
    
    with col2:
        # Top performing schools
        ranking = df_filtered[df_filtered["Year"] == 2025].groupby("School")["Completion_Rate"].mean().sort_values(ascending=False).reset_index()
        
        fig3 = px.bar(
            ranking,
            x="School",
            y="Completion_Rate",
            title="School Ranking by Completion Rate (2025)",
            color="Completion_Rate",
            text_auto=True
        )
        st.plotly_chart(fig3, use_container_width=True)

# ==============================
# TAB 2: Enrollment
# ==============================
with tab2:
    st.subheader("Enrollment Trends")
    
    enrollment_data = df_filtered.groupby(["Year", "School"])["Enrollment"].sum().reset_index()
    
    fig4 = px.bar(
        enrollment_data,
        x="Year",
        y="Enrollment",
        color="School",
        title="Enrollment by School",
        barmode="stack",
        text_auto=True
    )
    st.plotly_chart(fig4, use_container_width=True)
    
    col1, col2 = st.columns(2)
    
    with col1:
        # Learning mode distribution
        mode_data = df_filtered.groupby(["Year", "Learning_Mode"])["Enrollment"].sum().reset_index()
        
        fig5 = px.bar(
            mode_data,
            x="Year",
            y="Enrollment",
            color="Learning_Mode",
            title="Learning Mode Distribution",
            barmode="stack"
        )
        st.plotly_chart(fig5, use_container_width=True)
    
    with col2:
        # Fastest growing schools
        growth_data = df_filtered.groupby(["Year", "School"])["Enrollment"].sum().reset_index()
        growth_2023 = growth_data[growth_data["Year"] == 2023].set_index("School")["Enrollment"]
        growth_2025 = growth_data[growth_data["Year"] == 2025].set_index("School")["Enrollment"]
        
        growth_rate = ((growth_2025 - growth_2023) / growth_2023 * 100).sort_values(ascending=False).reset_index()
        growth_rate.columns = ["School", "Growth_Percent"]
        
        fig6 = px.bar(
            growth_rate,
            x="School",
            y="Growth_Percent",
            title="Fastest Growing Schools (2023-2025)",
            color="Growth_Percent",
            text_auto=True
        )
        st.plotly_chart(fig6, use_container_width=True)
    
    # Graduates vs Enrollment
    st.subheader("Enrollment vs Graduates")
    summary = df_filtered.groupby("Year").agg({
        "Enrollment": "sum",
        "Graduates": "sum"
    }).reset_index()
    
    fig7 = px.bar(
        summary,
        x="Year",
        y=["Enrollment", "Graduates"],
        title="Total Enrollment vs Graduates",
        barmode="group",
        text_auto=True
    )
    st.plotly_chart(fig7, use_container_width=True)

# ==============================
# TAB 3: Financials
# ==============================
with tab3:
    st.subheader("Financial Performance")
    
    finance_year = df_finance[df_finance["Year"].isin(years)]
    
    fig8 = px.line(
        finance_year,
        x="Year",
        y=["Total_Revenue", "Total_Expenses", "Net_Profit"],
        title="Revenue, Expenses & Profit (KES Millions)",
        markers=True
    )
    st.plotly_chart(fig8, use_container_width=True)
    
    col1, col2 = st.columns(2)
    
    with col1:
        # Revenue breakdown
        rev_2025 = finance_year[finance_year["Year"] == 2025].iloc[0]
        revenue_data = pd.DataFrame({
            "Source": ["Tuition", "Research Grants", "Donations", "Other"],
            "Amount": [rev_2025["Tuition_Revenue"], rev_2025["Research_Grants"], rev_2025["Donations"], rev_2025["Other_Income"]]
        })
        
        fig9 = px.pie(
            revenue_data,
            values="Amount",
            names="Source",
            title="Revenue Breakdown (2025)",
            hole=0.3
        )
        st.plotly_chart(fig9, use_container_width=True)
    
    with col2:
        # Expense breakdown
        expense_data = pd.DataFrame({
            "Expense": ["Salaries", "Operations", "Infrastructure", "Research"],
            "Amount": [rev_2025["Salaries"], rev_2025["Operations"], rev_2025["Infrastructure"], rev_2025["Research"]]
        })
        
        fig10 = px.pie(
            expense_data,
            values="Amount",
            names="Expense",
            title="Expense Breakdown (2025)",
            hole=0.3
        )
        st.plotly_chart(fig10, use_container_width=True)
    
    # Financial metrics
    st.subheader("Financial Health")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        profit_margin = (rev_2025["Net_Profit"] / rev_2025["Total_Revenue"]) * 100
        st.metric("Profit Margin", f"{profit_margin:.1f}%")
    
    with col2:
        rev_growth = ((finance_year[finance_year["Year"] == 2025]["Total_Revenue"].values[0] - 
                       finance_year[finance_year["Year"] == 2023]["Total_Revenue"].values[0]) / 
                      finance_year[finance_year["Year"] == 2023]["Total_Revenue"].values[0]) * 100
        st.metric("Revenue Growth (3yr)", f"{rev_growth:.1f}%")
    
    with col3:
        expense_ratio = (rev_2025["Total_Expenses"] / rev_2025["Total_Revenue"]) * 100
        st.metric("Expense Ratio", f"{expense_ratio:.1f}%")

# ==============================
# TAB 4: Insights
# ==============================
with tab4:
    st.subheader("Key Institutional Insights")
    
    # Best performing school
    st.markdown("### 🏆 Top Performing School")
    best_school = ranking.iloc[0]["School"] if not ranking.empty else "N/A"
    best_rate = ranking.iloc[0]["Completion_Rate"] if not ranking.empty else 0
    st.metric("Highest Completion Rate", f"{best_school} - {best_rate}%")
    
    # Most popular mode
    st.markdown("### 📱 Most Popular Learning Mode (2025)")
    mode_2025 = df_filtered[df_filtered["Year"] == 2025].groupby("Learning_Mode")["Enrollment"].sum()
    top_mode = mode_2025.idxmax() if not mode_2025.empty else "N/A"
    st.metric("Leading Learning Mode", top_mode)
    
    # Strategic recommendations
    st.markdown("### 📋 Strategic Recommendations")
    
    recommendations = [
        "**Digital Transformation** - Increase online and blended learning options to reach 50% by 2026",
        "**Industry Partnerships** - Enhance graduate employability through internships and industry links",
        "**Research Investment** - Increase research funding to boost institutional ranking",
        "**Student Support** - Implement mentorship programs for at-risk students",
        "**Infrastructure Upgrade** - Modernize facilities to support blended learning"
    ]
    
    for rec in recommendations:
        st.info(rec)
    
    # Growth trajectory
    st.markdown("### 📈 Growth Trajectory")
    enrollment_trend = df_filtered.groupby("Year")["Enrollment"].sum().reset_index()
    
    fig11 = px.scatter(
        enrollment_trend,
        x="Year",
        y="Enrollment",
        title="Enrollment Growth (2023-2025)",
        trendline="ols",
        markers=True,
        size=[30, 30, 30]
    )
    st.plotly_chart(fig11, use_container_width=True)

# Data Download
st.markdown("---")
st.subheader("📎 Download Data")

csv = df_filtered.to_csv(index=False).encode("utf-8")
st.download_button("Download University Data as CSV", csv, "jawabu_university_data.csv", "text/csv")

with st.expander("View Raw Data"):
    st.dataframe(df_filtered, use_container_width=True)

# Footer
st.markdown("---")
st.caption("📌 Jawabu University Dashboard | Academic Year 2023-2025")
