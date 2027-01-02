
import streamlit as st


def show_analysis_explanation(
    title,
    introduction,
    interpretation,
    business_relevance,
    key_takeaway
):

    with st.expander(
        f"📖 Understand this analysis: {title}",
        expanded=True
    ):

        st.markdown(f"""
        ### {title}

        ### Analytical Overview

        {introduction}

        ### Detailed Interpretation

        {interpretation}

        ### Business Relevance

        {business_relevance}

        ### Key Takeaway

        {key_takeaway}
        """)


EXPLANATIONS = {

    "Executive Overview": {
        "introduction": """
        The Executive Overview provides a comprehensive
        snapshot of the overall business performance.
        It brings together important financial and
        operational indicators in one analytical view.
        """,
        "interpretation": """
        Total Sales measures revenue generated.
        Gross Profit measures the difference between
        sales and associated costs.

        Total Orders, Units Sold and Customer Count
        provide insights into transaction activity,
        product movement and customer reach.

        Average Order Value and Gross Profit Margin
        provide additional financial perspectives.
        """,
        "business_relevance": """
        Management can use these indicators to monitor
        business health, evaluate profitability and
        identify areas requiring further investigation.
        """,
        "key_takeaway": """
        A consolidated view of business performance
        supports informed managerial decisions.
        """
    },

    "Sales Trend Analysis": {
        "introduction": """
        Sales Trend Analysis examines changes in revenue
        across monthly and quarterly periods.
        """,
        "interpretation": """
        Monthly charts illustrate revenue movements
        over time. Quarterly comparisons provide a
        broader perspective on sales performance.

        Comparing sales and profit helps determine
        whether revenue changes are accompanied by
        changes in profitability.
        """,
        "business_relevance": """
        Trend analysis can support forecasting,
        budgeting, inventory planning and sales
        performance monitoring.
        """,
        "key_takeaway": """
        Understanding historical sales movements
        helps businesses evaluate their performance
        over time.
        """
    },

    "Regional Performance": {
        "introduction": """
        Regional Performance examines the geographical
        distribution of sales and profitability.
        """,
        "interpretation": """
        Regional sales comparisons identify differences
        in revenue contribution. Sales share charts
        illustrate the relative contribution of each
        region.

        Comparing revenue and gross profit provides
        a broader understanding of regional financial
        performance.
        """,
        "business_relevance": """
        Regional insights can support market expansion,
        resource allocation, distribution planning
        and geographical marketing strategies.
        """,
        "key_takeaway": """
        Regional performance should be evaluated
        through both revenue and profitability.
        """
    },

    "Product and Division Analysis": {
        "introduction": """
        This section examines the contribution of
        individual products and business divisions.
        """,
        "interpretation": """
        Top product charts identify products with
        higher sales and gross profit contributions.

        Division comparisons evaluate how different
        business divisions contribute to overall
        business performance.
        """,
        "business_relevance": """
        These insights can support inventory
        management, product promotion, pricing
        strategies and product portfolio decisions.
        """,
        "key_takeaway": """
        Understanding product contribution helps
        businesses prioritise their product portfolio.
        """
    },

    "Customer Analytics": {
        "introduction": """
        Customer Analytics examines customer-level
        purchasing activity and revenue contribution.
        """,
        "interpretation": """
        Top customer analysis identifies customers
        generating the highest sales contribution.

        Revenue versus Orders analysis examines the
        relationship between customer transaction
        frequency and revenue generation.
        """,
        "business_relevance": """
        Customer insights can support customer
        retention, relationship management and
        targeted marketing strategies.
        """,
        "key_takeaway": """
        Understanding customer contribution helps
        strengthen customer relationship strategies.
        """
    },

    "Financial Performance": {
        "introduction": """
        Financial Performance Analysis evaluates
        the relationship between revenue, costs
        and gross profitability.
        """,
        "interpretation": """
        Gross Profit measures the difference between
        sales and associated costs.

        Gross Profit Margin indicates gross profit
        as a proportion of sales revenue.

        Financial charts help examine the relationship
        between revenue generation and profitability.
        """,
        "business_relevance": """
        Financial analysis supports cost monitoring,
        pricing decisions, budgeting and profitability
        evaluation.
        """,
        "key_takeaway": """
        Strong financial performance requires
        effective revenue and cost management.
        """
    },

    "Statistical Analysis": {
        "introduction": """
        Statistical Analysis examines distributions,
        variations and relationships within the
        numerical business dataset.
        """,
        "interpretation": """
        Histograms illustrate transaction distributions.
        Box plots examine the spread of observations
        and potential outliers.

        Correlation analysis evaluates the direction
        and strength of linear associations between
        numerical variables. Correlation does not
        establish causation.
        """,
        "business_relevance": """
        Statistical analysis helps identify unusual
        observations and understand variations in
        business performance.
        """,
        "key_takeaway": """
        Statistical methods provide additional
        evidence for understanding business data.
        """
    },

    "Seasonality Analysis": {
        "introduction": """
        Seasonality Analysis examines monthly sales
        movements and potential recurring patterns.
        """,
        "interpretation": """
        Monthly heatmaps illustrate sales intensity
        across different months and years.

        Comparing similar months across years can
        help investigate recurring patterns.
        """,
        "business_relevance": """
        Monthly sales analysis can support inventory
        preparation, marketing schedules and
        operational planning.
        """,
        "key_takeaway": """
        Understanding recurring sales patterns
        can improve business planning.
        """
    },

    "Pareto Analysis": {
        "introduction": """
        Pareto Analysis examines how sales contribution
        is distributed across individual products.
        """,
        "interpretation": """
        Products are arranged according to sales
        contribution, and cumulative percentages
        illustrate the concentration of revenue.
        """,
        "business_relevance": """
        This analysis can support product prioritisation,
        inventory management and product portfolio
        evaluation.
        """,
        "key_takeaway": """
        Identifying high-contribution products
        helps improve product management decisions.
        """
    },

    "Strategic Recommendations": {
        "introduction": """
        This section connects the different analytical
        findings with potential business strategies.
        """,
        "interpretation": """
        Sales trends can support revenue planning.
        Regional analysis can inform market expansion.
        Product analytics can support inventory
        decisions, while customer analysis can
        contribute to retention strategies.

        Financial analysis can help identify
        opportunities for cost management.
        """,
        "business_relevance": """
        Management can combine these findings with
        market information, customer feedback and
        operational considerations before implementing
        business strategies.
        """,
        "key_takeaway": """
        The objective of business intelligence is
        to transform raw data into actionable
        information for informed decisions.
        """
    }
}


def display_explanation(section_name):

    if section_name in EXPLANATIONS:

        details = EXPLANATIONS[section_name]

        show_analysis_explanation(
            section_name,
            details["introduction"],
            details["interpretation"],
            details["business_relevance"],
            details["key_takeaway"]
        )
from explanations import display_explanation
st.header("1. Executive Overview")

# Your executive KPI cards and charts here

display_explanation("Executive Overview")
display_explanation("Sales Trend Analysis")

display_explanation("Regional Performance")

display_explanation("Product and Division Analysis")

display_explanation("Customer Analytics")

display_explanation("Financial Performance")

display_explanation("Statistical Analysis")

display_explanation("Seasonality Analysis")

display_explanation("Pareto Analysis")

display_explanation("Strategic Recommendations")
