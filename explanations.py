
import streamlit as st


# ==========================================================
# NEON ANALYTICS EXPLANATION MODULE
# ==========================================================

def apply_explanation_style():

    st.markdown("""
    <style>

    /* MAIN EXPLANATION PANEL */
    div[data-testid="stExpander"] {
        background: linear-gradient(
            135deg,
            #091629,
            #112744,
            #172e50
        ) !important;

        border: 1px solid rgba(0, 229, 255, 0.55) !important;
        border-radius: 18px !important;

        box-shadow:
            0 0 8px rgba(0, 229, 255, 0.25),
            0 0 20px rgba(0, 229, 255, 0.12);

        transition: all 0.35s ease;
        margin-top: 15px;
        margin-bottom: 22px;
    }

    div[data-testid="stExpander"]:hover {
        border-color: #00e5ff !important;

        box-shadow:
            0 0 12px rgba(0, 229, 255, 0.55),
            0 0 30px rgba(0, 229, 255, 0.2);

        transform: translateY(-3px);
    }

    /* EXPANDER HEADING */
    div[data-testid="stExpander"] summary {
        color: #00e5ff !important;
        font-weight: 800 !important;
        font-size: 17px !important;
    }

    /* EXPLANATION CONTENT */
    .neon-explanation {
        background: linear-gradient(
            135deg,
            rgba(9, 22, 41, 0.98),
            rgba(18, 39, 68, 0.98)
        );

        border-left: 4px solid #00e5ff;
        border-radius: 12px;

        padding: 22px;
        margin-top: 12px;

        box-shadow:
            0 0 12px rgba(0, 229, 255, 0.12);
    }

    /* MAIN TITLE */
    .neon-title {
        color: #00e5ff;
        font-size: 25px;
        font-weight: 900;
        letter-spacing: 1px;

        text-shadow:
            0 0 5px #00e5ff,
            0 0 12px rgba(0, 229, 255, 0.65);

        margin-bottom: 20px;
    }

    /* SECTION HEADINGS */
    .neon-heading {
        color: #00f5c4;
        font-size: 19px;
        font-weight: 800;

        margin-top: 22px;
        margin-bottom: 9px;

        text-shadow:
            0 0 7px rgba(0, 245, 196, 0.5);
    }

    /* EXPLANATION TEXT */
    .neon-text {
        color: #d7e8fa;
        font-size: 15px;
        line-height: 1.9;
        text-align: justify;
        margin-bottom: 12px;
    }

    /* TAKEAWAY PANEL */
    .neon-takeaway {
        background: linear-gradient(
            90deg,
            rgba(0, 229, 255, 0.12),
            rgba(0, 245, 196, 0.10)
        );

        border: 1px solid rgba(0, 245, 196, 0.6);
        border-radius: 12px;

        padding: 16px;
        margin-top: 18px;

        color: #ffffff;
        line-height: 1.8;

        box-shadow:
            0 0 12px rgba(0, 245, 196, 0.12);
    }

    /* ANIMATED NEON LINE */
    @keyframes neonPulse {
        0% {
            opacity: 0.55;
            box-shadow: 0 0 5px #00e5ff;
        }

        50% {
            opacity: 1;
            box-shadow:
                0 0 15px #00e5ff,
                0 0 25px #00e5ff;
        }

        100% {
            opacity: 0.55;
            box-shadow: 0 0 5px #00e5ff;
        }
    }

    .neon-line {
        height: 2px;
        width: 100%;
        background: linear-gradient(
            90deg,
            #00e5ff,
            #00f5c4,
            #7c4dff
        );

        animation: neonPulse 2.5s infinite;
        margin: 15px 0;
        border-radius: 10px;
    }

    /* ANALYTICS LABEL */
    .neon-label {
        display: inline-block;

        color: #00f5c4;
        background: rgba(0, 245, 196, 0.10);

        border: 1px solid rgba(0, 245, 196, 0.5);
        border-radius: 20px;

        padding: 6px 13px;
        font-size: 12px;
        font-weight: 800;
        letter-spacing: 1px;

        margin-bottom: 12px;
    }

    </style>
    """, unsafe_allow_html=True)


# ==========================================================
# EXPLANATION DISPLAY FUNCTION
# ==========================================================

def show_analysis_explanation(
    title,
    introduction,
    interpretation,
    business_relevance,
    key_takeaway
):

    with st.expander(
        f"📖 EXPLORE ANALYTICS | {title}",
        expanded=True
    ):

        st.markdown(f"""
        <div class="neon-explanation">

            <div class="neon-label">
                BUSINESS INTELLIGENCE INSIGHTS
            </div>

            <div class="neon-title">
                {title}
            </div>

            <div class="neon-line"></div>

            <div class="neon-heading">
                01 | Analytical Overview
            </div>

            <div class="neon-text">
                {introduction}
            </div>

            <div class="neon-heading">
                02 | Detailed Interpretation
            </div>

            <div class="neon-text">
                {interpretation}
            </div>

            <div class="neon-heading">
                03 | Business Relevance
            </div>

            <div class="neon-text">
                {business_relevance}
            </div>

            <div class="neon-takeaway">
                <strong style="color:#00f5c4;">
                    KEY TAKEAWAY
                </strong>
                <br><br>
                {key_takeaway}
            </div>

        </div>
        """, unsafe_allow_html=True)


# ==========================================================
# ALL DASHBOARD EXPLANATIONS
# ==========================================================

EXPLANATIONS = {

    "Executive Overview": {
        "introduction": """
        The Executive Overview provides a comprehensive snapshot
        of the overall business performance of Nassau Candy Distributor.
        It brings together essential financial and operational indicators
        into a consolidated analytical environment.

        The section focuses on revenue, gross profit, orders,
        units sold, customer count, average order value and costs.
        """,

        "interpretation": """
        Total Sales represents the revenue generated through
        recorded transactions. Gross Profit represents the
        difference between sales revenue and associated costs.

        Total Orders indicates transaction activity, while
        Units Sold measures product movement. Customer Count
        provides an overview of the customer base.

        Average Order Value measures revenue per transaction,
        while Gross Profit Margin expresses gross profit
        relative to total sales.

        Together, these indicators provide different perspectives
        on business scale, revenue generation and profitability.
        """,

        "business_relevance": """
        Management can use these indicators to monitor business
        performance, assess financial health and identify areas
        requiring deeper investigation.

        Comparing revenue with gross profit is particularly
        important because increasing sales do not necessarily
        guarantee stronger profitability.
        """,

        "key_takeaway": """
        The Executive Overview establishes a foundation for
        understanding business performance through consolidated
        financial and operational indicators.
        """
    },

    "Sales Trend Analysis": {
        "introduction": """
        Sales Trend Analysis investigates changes in revenue
        across monthly and quarterly periods. It provides
        a chronological understanding of business performance
        and helps identify fluctuations in sales activity.

        The analysis makes it possible to examine the
        direction and consistency of revenue generation.
        """,

        "interpretation": """
        Monthly sales visualisations illustrate how revenue
        changes throughout the observation period.

        Quarterly comparisons provide a broader perspective
        by grouping monthly performance into three-month periods.

        Sales and gross profit comparisons help evaluate
        whether changes in revenue are accompanied by
        corresponding changes in profitability.

        Observed fluctuations may reflect differences in
        customer demand, purchasing behaviour or market activity.
        These explanations require further investigation.
        """,

        "business_relevance": """
        Sales trend analysis can support revenue forecasting,
        budgeting, inventory preparation and sales planning.

        It also allows management to examine periods of
        comparatively strong or weak sales activity and
        evaluate the consistency of revenue generation.
        """,

        "key_takeaway": """
        Understanding historical sales movements helps
        businesses evaluate performance over time and
        improve future planning.
        """
    },

    "Regional Performance": {
        "introduction": """
        Regional Performance Analysis examines the geographical
        distribution of sales and profitability across
        different business regions.

        It investigates the contribution of geographical
        markets to the organisation's overall financial activity.
        """,

        "interpretation": """
        Regional Sales comparisons identify differences
        in revenue generation across geographical areas.

        Regional Sales Share illustrates the proportion
        of total sales contributed by each region.

        Comparing regional sales with gross profit provides
        additional information about financial contribution.

        Treemaps and comparative charts provide complementary
        views of geographical business performance.
        """,

        "business_relevance": """
        Regional insights can support geographical expansion,
        resource allocation, distribution planning and
        regional marketing strategies.

        Management can also investigate regions where
        revenue and profitability show different patterns.
        """,

        "key_takeaway": """
        Geographical performance should be evaluated
        through both revenue generation and profitability.
        """
    },

    "Product and Division Analysis": {
        "introduction": """
        Product and Division Analysis examines the contribution
        of individual products and business divisions to
        overall revenue and gross profit.

        It provides an understanding of the composition
        and financial contribution of the product portfolio.
        """,

        "interpretation": """
        Top Products by Sales identifies products generating
        comparatively higher revenue.

        Top Products by Profit evaluates product contribution
        from a profitability perspective.

        Division-level comparisons examine differences
        in the financial contribution of business divisions.

        Hierarchical visualisations help explore relationships
        between regions, divisions and products.
        """,

        "business_relevance": """
        These insights can support inventory management,
        product promotion, pricing decisions and product
        portfolio optimisation.

        Management can investigate products that generate
        substantial revenue as well as those with stronger
        profitability contributions.
        """,

        "key_takeaway": """
        Effective product management requires understanding
        both sales contribution and financial profitability.
        """
    },

    "Customer Analytics": {
        "introduction": """
        Customer Analytics examines customer-level purchasing
        activity and revenue contribution.

        It helps understand how individual customers
        contribute to the overall business and provides
        a basis for examining purchasing behaviour.
        """,

        "interpretation": """
        Top Customer Analysis identifies customers
        generating the highest recorded sales contribution.

        Revenue versus Orders analysis examines the
        relationship between customer transaction
        frequency and revenue generation.

        Customer Revenue Distribution provides an
        understanding of how revenue is distributed
        across the customer base.
        """,

        "business_relevance": """
        Customer analytics can support customer retention,
        relationship management, targeted marketing
        and customer segmentation.

        It can also help identify customer concentration
        and the importance of major customers.
        """,

        "key_takeaway": """
        Understanding customer contribution can strengthen
        customer relationship management and retention strategies.
        """
    },

    "Financial Performance": {
        "introduction": """
        Financial Performance Analysis evaluates the
        relationship between revenue, costs and gross
        profitability.

        The objective is to understand how sales revenue
        translates into gross profit.
        """,

        "interpretation": """
        Gross Profit measures the difference between
        sales and associated costs.

        Gross Profit Margin indicates the proportion
        of sales retained as gross profit.

        Financial charts help examine the relationship
        between revenue generation and profitability.

        Sales and profit distributions also provide
        information about variations in financial performance.
        """,

        "business_relevance": """
        Financial analysis supports cost monitoring,
        pricing strategies, budgeting and profitability
        evaluation.

        It can help management investigate opportunities
        for improving financial efficiency.
        """,

        "key_takeaway": """
        Sustainable financial performance requires
        effective revenue generation and cost management.
        """
    },

    "Statistical Analysis": {
        "introduction": """
        Statistical Analysis examines distributions,
        variations and relationships within the numerical
        business dataset.

        It complements descriptive business analysis
        by providing additional statistical perspectives.
        """,

        "interpretation": """
        Histograms illustrate the distribution of
        transaction sales values.

        Box plots examine the spread of observations,
        central tendencies and potential outliers.

        Correlation analysis evaluates the direction
        and strength of linear associations between
        selected numerical variables.

        Correlation does not establish causation,
        and statistical associations should be
        interpreted within the context of the data.
        """,

        "business_relevance": """
        Statistical analysis helps identify unusual
        observations, understand financial variability
        and generate questions for further investigation.

        It also provides an additional foundation
        for evidence-based business decisions.
        """,

        "key_takeaway": """
        Statistical techniques transform transaction-level
        information into useful analytical evidence.
        """
    },

    "Seasonality Analysis": {
        "introduction": """
        Seasonality Analysis examines monthly sales
        movements and investigates potential recurring
        patterns across different periods.
        """,

        "interpretation": """
        Monthly heatmaps illustrate sales intensity
        across months and years.

        Comparing similar months across different years
        can help identify recurring patterns and
        changes in revenue generation.

        Observed monthly fluctuations should not
        automatically be treated as seasonal effects
        without additional evidence.
        """,

        "business_relevance": """
        Monthly performance analysis can support
        inventory preparation, marketing schedules,
        staffing decisions and operational planning.
        """,

        "key_takeaway": """
        Understanding recurring sales patterns can
        improve demand management and business planning.
        """
    },

    "Pareto Analysis": {
        "introduction": """
        Pareto Analysis examines how sales contribution
        is distributed across individual products.

        It investigates whether a relatively small
        group of products accounts for a substantial
        share of overall sales.
        """,

        "interpretation": """
        Products are arranged according to their
        sales contribution.

        Cumulative sales percentages illustrate
        how the combined contribution of products
        increases as additional products are included.

        This provides a visual understanding of
        product-level revenue concentration.
        """,

        "business_relevance": """
        Pareto analysis can support inventory
        prioritisation, product portfolio evaluation
        and the identification of products deserving
        greater commercial attention.
        """,

        "key_takeaway": """
        Understanding product contribution helps
        businesses prioritise their product portfolios.
        """
    },

    "Strategic Recommendations": {
        "introduction": """
        Strategic Business Recommendations connect
        the dashboard's analytical dimensions with
        potential managerial decisions.

        The objective is to translate descriptive
        information into practical business insights.
        """,

        "interpretation": """
        Sales trends can support revenue planning.

        Regional analysis can inform geographical
        market evaluation.

        Product analytics can support inventory
        prioritisation and portfolio management.

        Customer analytics can contribute to
        customer retention strategies.

        Financial analysis can identify areas
        requiring further cost and profitability
        investigation.
        """,

        "business_relevance": """
        Management should combine these insights
        with market information, operational
        constraints, customer feedback and business
        objectives before implementing strategies.

        Proposed actions should be evaluated
        periodically using measurable outcomes.
        """,

        "key_takeaway": """
        Business intelligence transforms raw data
        into actionable information for informed
        and sustainable managerial decisions.
        """
    }
}


# ==========================================================
# DISPLAY FUNCTION
# ==========================================================

def display_explanation(section_name):

    if section_name not in EXPLANATIONS:
        st.warning(
            f"No explanation found for {section_name}."
        )
        return

    details = EXPLANATIONS[section_name]

    show_analysis_explanation(
        section_name,
        details["introduction"],
        details["interpretation"],
        details["business_relevance"],
        details["key_takeaway"]
    )

