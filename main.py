
import base64
import streamlit as st
from prediction_helper import predict


# ============================================================
# 1. PAGE CONFIGURATION
# ============================================================

st.set_page_config(
    page_title="PremiumPulse | Health Insurance Predictor",
    page_icon=":material/health_and_safety:",
    layout="wide",
    initial_sidebar_state="collapsed"
)


# ============================================================
# 2. DESIGN SYSTEM AND CSS
# ============================================================

st.html("""
<style>

:root {
    --primary: #1D4ED8;
    --primary-dark: #1E3A8A;
    --secondary: #0F766E;
    --accent: #14B8A6;
    --background: #F8FAFC;
    --card: #FFFFFF;
    --text-primary: #0F172A;
    --text-secondary: #475569;
    --border: #E2E8F0;
    --success: #059669;
    --error: #DC2626;
}

/* PAGE LAYOUT */

.stApp {
    background: #F8FAFC;
    color: #0F172A;
    font-family: Inter, system-ui, -apple-system,
                 "Segoe UI", Roboto, sans-serif;
}

.block-container {
    max-width: 1380px;
    padding: 2rem 2rem 1.5rem;
}

[data-testid="stHeader"] {
    background: transparent;
}

/* BRAND HEADER */

.brand-header {
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 32px;
    padding: 8px 4px 22px;
    border-bottom: 1px solid #E2E8F0;
}

.brand-identity {
    display: flex;
    align-items: center;
    gap: 16px;
    flex-shrink: 0;
}

.brand-logo {
    width: 62px;
    height: 62px;
    background: #1D4ED8;
    border-radius: 14px;
    display: flex;
    align-items: center;
    justify-content: center;
}

.brand-name {
    color: #0F172A;
    font-size: 34px;
    font-weight: 800;
    letter-spacing: -1px;
    line-height: 1.2;
}

.brand-tagline {
    color: #475569;
    font-size: 14px;
    margin-top: 5px;
}

.header-description {
    border-left: 1px solid #CBD5E1;
    padding-left: 28px;
    max-width: 440px;
    font-size: 15px;
    color: #475569;
    line-height: 1.7;
}

/* HERO */

.hero {
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 24px;
    padding: 8px 4px;
}

.hero h1 {
    font-size: clamp(24px, 3vw, 32px);
    font-weight: 750;
    letter-spacing: -0.8px;
    color: #0F172A;
    margin: 0 0 6px;
    padding: 0;
}

.hero p {
    color: #475569;
    font-size: 14px;
    line-height: 1.6;
    margin: 0;
}

.hero-art {
    width: 115px;
    flex-shrink: 0;
}

/* FORM */

[data-testid="stForm"] {
    background: #FFFFFF;
    border: 1px solid #E2E8F0;
    border-radius: 16px;
    padding: 16px;
}

/* INPUT CARDS */

[data-testid="stVerticalBlockBorderWrapper"] {
    background: #FFFFFF;
    border-radius: 12px;
}

.section-header {
    display: flex;
    align-items: center;
    gap: 12px;
    min-height: 54px;
    margin-bottom: 4px;
}

.section-icon {
    width: 46px;
    height: 46px;
    border-radius: 10px;
    display: flex;
    align-items: center;
    justify-content: center;
    flex-shrink: 0;
}

.icon-blue {
    background: #DBEAFE;
}

.icon-teal {
    background: #CCFBF1;
}

.section-title {
    font-size: 17px;
    font-weight: 750;
    color: #0F172A;
    line-height: 1.3;
}

.section-description {
    font-size: 12px;
    color: #475569;
    margin-top: 4px;
    line-height: 1.4;
}

/* WIDGETS */

[data-testid="stWidgetLabel"] p {
    font-size: 13px !important;
    font-weight: 600 !important;
    color: #0F172A !important;
}

[data-testid="stNumberInput"] input {
    color: #0F172A !important;
}

div[data-baseweb="select"] > div,
div[data-baseweb="input"] {
    background: #F8FAFC !important;
    border-color: #CBD5E1 !important;
    border-radius: 8px !important;
    color: #0F172A !important;
}

div[data-baseweb="select"] {
    color: #0F172A !important;
}

div[data-baseweb="select"] svg {
    color: #475569 !important;
}

div[data-baseweb="select"] > div:focus-within,
div[data-baseweb="input"]:focus-within {
    border-color: #1D4ED8 !important;
}

/* PRIMARY BUTTON */

[data-testid="stFormSubmitButton"]
button[data-testid="stBaseButton-primaryFormSubmit"],

[data-testid="stFormSubmitButton"]
button[kind="primaryFormSubmit"],

[data-testid="stFormSubmitButton"]
button[kind="primary"] {

    background: #1D4ED8 !important;
    border: 1px solid #1D4ED8 !important;
    color: #FFFFFF !important;
    border-radius: 8px !important;
    min-height: 46px;
    font-weight: 650;
}

[data-testid="stFormSubmitButton"]
button[data-testid="stBaseButton-primaryFormSubmit"]:hover,

[data-testid="stFormSubmitButton"]
button[kind="primaryFormSubmit"]:hover,

[data-testid="stFormSubmitButton"]
button[kind="primary"]:hover {

    background: #1E3A8A !important;
    border-color: #1E3A8A !important;
}

/* RESET BUTTON */

[data-testid="stFormSubmitButton"]
button[data-testid="stBaseButton-secondaryFormSubmit"],

[data-testid="stFormSubmitButton"]
button[kind="secondaryFormSubmit"],

[data-testid="stFormSubmitButton"]
button[kind="secondary"] {

    background: #FFFFFF !important;
    border: 1px solid #CBD5E1 !important;
    color: #0F172A !important;
    border-radius: 8px !important;
    min-height: 46px;
    font-weight: 600;
}

/* ACCESSIBLE BUTTON FOCUS */

[data-testid="stFormSubmitButton"] button:focus {
    box-shadow: 0 0 0 2px #BFDBFE !important;
    outline: none !important;
}

[data-testid="stFormSubmitButton"] button:focus-visible {
    outline: 3px solid #60A5FA !important;
    outline-offset: 2px;
}

/* RESULT CARD */

.result-card {
    background: #F0FDFA;
    border: 1px solid #CCFBF1;
    border-radius: 14px;
    padding: 22px;
}

.result-heading {
    display: flex;
    align-items: center;
    gap: 12px;
    font-size: 22px;
    font-weight: 750;
    color: #0F172A;
    margin-bottom: 18px;
}

.result-grid {
    display: grid;
    grid-template-columns: 1.1fr 1fr;
    gap: 28px;
    align-items: center;
}

.premium-panel {
    padding: 8px 18px;
}

.premium-label {
    font-size: 15px;
    font-weight: 600;
    color: #334155;
}

.premium-value {
    font-size: clamp(38px, 5vw, 58px);
    font-weight: 800;
    letter-spacing: -1.5px;
    color: #047857;
    line-height: 1.25;
    margin: 5px 0 12px;
    font-variant-numeric: tabular-nums;
}

.monthly-equivalent {
    display: inline-block;
    background: #CCFBF1;
    border-radius: 8px;
    padding: 9px 14px;
    color: #115E59;
    font-size: 14px;
    font-weight: 600;
}

.monthly-caption {
    font-size: 12px;
    font-weight: 400;
    color: #475569;
    margin-top: 3px;
}

/* RESULT DETAILS */

.details-panel {
    border-left: 1px solid #CBD5E1;
    padding: 8px 0 8px 26px;
}

.detail-row {
    display: flex;
    justify-content: space-between;
    align-items: center;
    flex-wrap: wrap;
    gap: 10px;
    padding: 12px 0;
    font-size: 14px;
    color: #475569;
    border-bottom: 1px solid #DCE7E7;
}

.detail-row:last-child {
    border-bottom: none;
}

.detail-row strong {
    color: #0F172A;
    font-weight: 650;
}

/* DISCLAIMER */

.disclaimer {
    display: flex;
    align-items: center;
    gap: 10px;
    background: #DBEAFE;
    border-radius: 8px;
    padding: 10px 14px;
    margin-top: 18px;
    color: #1E3A8A;
    font-size: 12px;
    line-height: 1.6;
}

/* EMPTY STATE */

.empty-card {
    background: #FFFFFF;
    border: 1px solid #E2E8F0;
    border-radius: 14px;
    padding: 18px;
}

.empty-state {
    text-align: center;
    padding: 24px 16px;
    border: 1px dashed #CBD5E1;
    border-radius: 10px;
}

.empty-title {
    color: #0F172A;
    font-size: 17px;
    font-weight: 700;
    margin: 8px 0 5px;
}

.empty-description {
    font-size: 13px;
    color: #475569;
}

/* ABOUT SECTION */

.about-card {
    display: grid;
    grid-template-columns: 1.7fr 1fr;
    gap: 24px;
    background: #FFFFFF;
    border: 1px solid #E2E8F0;
    border-radius: 12px;
    padding: 18px 22px;
}

.about-title {
    color: #0F172A;
    font-size: 16px;
    font-weight: 750;
    margin-bottom: 8px;
}

.about-text {
    color: #475569;
    font-size: 13px;
    line-height: 1.7;
}

.tech-stack {
    border-left: 1px solid #E2E8F0;
    padding-left: 20px;
}

.tech-tag {
    display: inline-block;
    background: #F8FAFC;
    border: 1px solid #CBD5E1;
    border-radius: 6px;
    padding: 5px 10px;
    margin: 3px 3px 3px 0;
    font-size: 12px;
    color: #334155;
    font-weight: 550;
}

/* FOOTER */

.footer {
    display: flex;
    align-items: center;
    justify-content: space-between;
    flex-wrap: wrap;
    gap: 12px;
    border-top: 1px solid #E2E8F0;
    padding-top: 15px;
    color: #475569;
    font-size: 12px;
}

.footer a {
    color: #1D4ED8;
    font-weight: 650;
    text-decoration: none;
}

.footer a:hover {
    text-decoration: underline;
}

/* RESPONSIVE DESIGN */

@media (max-width: 900px) {

    .brand-header {
        flex-wrap: wrap;
        gap: 14px;
    }

    .header-description {
        border-left: none;
        padding-left: 0;
        max-width: 100%;
    }
}

@media (max-width: 768px) {

    .block-container {
        padding: 1rem;
    }

    .brand-name {
        font-size: 27px;
    }

    .brand-identity {
        flex-shrink: 1;
    }

    .brand-logo {
        width: 48px;
        height: 48px;
        flex-shrink: 0;
    }

    .hero-art {
        display: none;
    }

    .result-grid,
    .about-card {
        grid-template-columns: 1fr;
        gap: 16px;
    }

    .details-panel,
    .tech-stack {
        border-left: none;
        border-top: 1px solid #CBD5E1;
        padding: 14px 0 0;
    }

    .premium-panel {
        padding: 0;
    }

    .result-card {
        padding: 16px;
    }

    [data-testid="stForm"] {
        padding: 12px;
    }
}

</style>
""")


# ============================================================
# 3. ORIGINAL CATEGORICAL OPTIONS
# ============================================================

categorical_options = {
    "Gender": [
        "Male",
        "Female"
    ],

    "Marital Status": [
        "Unmarried",
        "Married"
    ],

    "BMI Category": [
        "Normal",
        "Obesity",
        "Overweight",
        "Underweight"
    ],

    "Smoking Status": [
        "No Smoking",
        "Regular",
        "Occasional"
    ],

    "Employment Status": [
        "Salaried",
        "Self-Employed",
        "Freelancer",
        ""
    ],

    "Region": [
        "Northwest",
        "Southeast",
        "Northeast",
        "Southwest"
    ],

    "Medical History": [
        "No Disease",
        "Diabetes",
        "High blood pressure",
        "Diabetes & High blood pressure",
        "Thyroid",
        "Heart disease",
        "High blood pressure & Heart disease",
        "Diabetes & Thyroid",
        "Diabetes & Heart disease"
    ],

    "Insurance Plan": [
        "Bronze",
        "Silver",
        "Gold"
    ]
}


# ============================================================
# 4. SESSION STATE AND RESET
# ============================================================

defaults = {
    "age": 18,
    "dependants": 0,
    "income": 0,
    "genetical_risk": 0,
    "gender": "Male",
    "marital_status": "Unmarried",
    "bmi": "Normal",
    "smoking": "No Smoking",
    "employment": "Salaried",
    "region": "Northwest",
    "medical_history": "No Disease",
    "insurance_plan": "Bronze"
}

for key, value in defaults.items():
    if key not in st.session_state:
        st.session_state[key] = value

if "prediction_result" not in st.session_state:
    st.session_state.prediction_result = None

if "prediction_error" not in st.session_state:
    st.session_state.prediction_error = False


def reset_form():

    for key, value in defaults.items():
        st.session_state[key] = value

    st.session_state.prediction_result = None
    st.session_state.prediction_error = False


# ============================================================
# 5. SVG IMAGE HELPER
# ============================================================

def svg_image(svg, width=24, alt=""):

    encoded = base64.b64encode(
        svg.encode("utf-8")
    ).decode("utf-8")

    return (
        f'<img src="data:image/svg+xml;base64,{encoded}" '
        f'width="{width}" alt="{alt}" '
        f'style="display:block;flex-shrink:0;">'
    )


# ============================================================
# 6. BRAND AND SECTION ICONS
# ============================================================

shield_icon = svg_image("""
<svg xmlns="http://www.w3.org/2000/svg"
viewBox="0 0 48 48">

<path d="M24 4L41 11V23
C41 33 33 40 24 44
C15 40 7 33 7 23V11Z"
fill="#1E40AF" stroke="white" stroke-width="2"/>

<path d="M24 13V33M14 23H34"
stroke="white" stroke-width="6"
stroke-linecap="round"/>

</svg>
""", 44)


personal_icon = svg_image("""
<svg xmlns="http://www.w3.org/2000/svg"
viewBox="0 0 24 24">

<circle cx="12" cy="7" r="4"
fill="#1D4ED8"/>

<path d="M4 21V19
A8 8 0 0 1 20 19V21Z"
fill="#1D4ED8"/>

</svg>
""", 26)


financial_icon = svg_image("""
<svg xmlns="http://www.w3.org/2000/svg"
viewBox="0 0 24 24">

<rect x="2" y="5" width="20" height="15"
rx="3" fill="#0F766E"/>

<rect x="15" y="10" width="8" height="6"
rx="2" fill="#14B8A6"/>

<circle cx="18" cy="13" r="1.2"
fill="white"/>

<path d="M5 5L17 2"
stroke="#0F766E" stroke-width="2"
stroke-linecap="round"/>

</svg>
""", 26)


health_icon = svg_image("""
<svg xmlns="http://www.w3.org/2000/svg"
viewBox="0 0 24 24">

<path d="M20.8 4.6
A5.5 5.5 0 0 0 13 4.6
L12 5.7L10.9 4.6
A5.5 5.5 0 0 0 3.1 12.4
L12 21L20.8 12.4
A5.5 5.5 0 0 0 20.8 4.6Z"
fill="#0F766E"/>

<path d="M3 12H8L10 8L13 16L15 12H21"
fill="none" stroke="white"
stroke-width="1.7"
stroke-linecap="round"
stroke-linejoin="round"/>

</svg>
""", 28)


success_icon = svg_image("""
<svg xmlns="http://www.w3.org/2000/svg"
viewBox="0 0 32 32">

<circle cx="16" cy="16" r="15"
fill="#059669"/>

<path d="M9 16L14 21L23 11"
fill="none" stroke="white"
stroke-width="2.8"
stroke-linecap="round"
stroke-linejoin="round"/>

</svg>
""", 34)


info_icon = svg_image("""
<svg xmlns="http://www.w3.org/2000/svg"
viewBox="0 0 24 24">

<circle cx="12" cy="12" r="11"
fill="#1D4ED8"/>

<circle cx="12" cy="7" r="1.3"
fill="white"/>

<path d="M12 11V17"
stroke="white" stroke-width="2"
stroke-linecap="round"/>

</svg>
""", 20)


calculator_icon = svg_image("""
<svg xmlns="http://www.w3.org/2000/svg"
viewBox="0 0 24 24"
fill="none" stroke="#64748B"
stroke-width="1.6"
stroke-linecap="round">

<rect x="5" y="2" width="14" height="20"
rx="2"/>

<path d="M8 6H16
M8 10H10M14 10H16
M8 14H10M14 14H16
M8 18H10M14 18H16"/>

</svg>
""", 34)


hero_art = svg_image("""
<svg xmlns="http://www.w3.org/2000/svg"
viewBox="0 0 200 140">

<ellipse cx="100" cy="75" rx="94" ry="58"
fill="#DBEAFE"/>

<rect x="89" y="17" width="77" height="108"
rx="9" fill="#1D4ED8"/>

<rect x="97" y="25" width="61" height="91"
rx="5" fill="white"/>

<rect x="113" y="12" width="29" height="17"
rx="5" fill="#1E3A8A"/>

<g stroke="#93C5FD" stroke-width="4"
stroke-linecap="round">
<path d="M110 48H145"/>
<path d="M110 65H145"/>
<path d="M110 82H145"/>
<path d="M110 99H145"/>
</g>

<path d="M62 39L100 54V81
C100 103 81 121 62 130
C43 121 24 103 24 81V54Z"
fill="#1D4ED8"/>

<path d="M62 63V100M44 81H80"
stroke="white" stroke-width="10"
stroke-linecap="round"/>

</svg>
""", 115)


# ============================================================
# 7. SECTION HEADER HELPER
# ============================================================

def section_header(icon, title, description, colour):

    st.html(f"""
    <div class="section-header">

        <div class="section-icon {colour}">
            {icon}
        </div>

        <div>
            <div class="section-title">
                {title}
            </div>

            <div class="section-description">
                {description}
            </div>
        </div>

    </div>
    """)


# ============================================================
# 8. BRAND HEADER
# ============================================================

st.html(f"""
<div class="brand-header">

    <div class="brand-identity">

        <div class="brand-logo">
            {shield_icon}
        </div>

        <div>
            <div class="brand-name">
                PremiumPulse
            </div>

            <div class="brand-tagline">
                Know your health insurance cost in seconds.
            </div>
        </div>

    </div>

    <div class="header-description">
        A smart health insurance premium estimator
        powered by machine learning.
    </div>

</div>

<div class="hero">

    <div>
        <h1>Health Insurance Premium Prediction</h1>

        <p>
            Enter your details to estimate your
            annual health insurance premium.
        </p>
    </div>

    <div class="hero-art">
        {hero_art}
    </div>

</div>
""")


# ============================================================
# 9. CUSTOMER INPUT FORM
# ============================================================

with st.form("premium_prediction_form", border=True):

    personal, financial, health = st.columns(
        3, gap="medium"
    )

    # PERSONAL INFORMATION

    with personal:

        with st.container(border=True):

            section_header(
                personal_icon,
                "Personal",
                "Basic information about you.",
                "icon-blue"
            )

            age = st.number_input(
                "Age (years)",
                min_value=18,
                max_value=100,
                step=1,
                key="age",
                help="Enter your age in completed years."
            )

            gender = st.selectbox(
                "Gender",
                categorical_options["Gender"],
                key="gender",
                help="Select a supported gender category."
            )

            marital_status = st.selectbox(
                "Marital Status",
                categorical_options["Marital Status"],
                key="marital_status",
                help="Select your current marital status."
            )

            number_of_dependants = st.number_input(
                "Number of Dependants",
                min_value=0,
                max_value=20,
                step=1,
                key="dependants",
                help="Number of dependants, from 0 to 20."
            )

    # FINANCIAL AND INSURANCE INFORMATION

    with financial:

        with st.container(border=True):

            section_header(
                financial_icon,
                "Financial & Insurance",
                "Your financial profile and plan details.",
                "icon-teal"
            )

            income_lakhs = st.number_input(
                "Income in Lakhs",
                min_value=0,
                max_value=200,
                step=1,
                key="income",
                help="Enter income in lakhs, from 0 to 200."
            )

            employment_status = st.selectbox(
                "Employment Status",
                categorical_options["Employment Status"],
                key="employment",
                help="Select your employment category."
            )

            insurance_plan = st.selectbox(
                "Insurance Plan",
                categorical_options["Insurance Plan"],
                key="insurance_plan",
                help="Choose Bronze, Silver or Gold."
            )

            region = st.selectbox(
                "Region",
                categorical_options["Region"],
                key="region",
                help="Select a region supported by the model."
            )

    # HEALTH AND LIFESTYLE INFORMATION

    with health:

        with st.container(border=True):

            section_header(
                health_icon,
                "Health & Lifestyle",
                "Health and lifestyle information.",
                "icon-teal"
            )

            bmi_category = st.selectbox(
                "BMI Category",
                categorical_options["BMI Category"],
                key="bmi",
                help="Select the applicable BMI category."
            )

            smoking_status = st.selectbox(
                "Smoking Status",
                categorical_options["Smoking Status"],
                key="smoking",
                help="Select the applicable smoking category."
            )

            medical_history = st.selectbox(
                "Medical History",
                categorical_options["Medical History"],
                key="medical_history",
                help="Select a supported medical history category."
            )

            genetical_risk = st.number_input(
                "Genetical Risk (0–5)",
                min_value=0,
                max_value=5,
                step=1,
                key="genetical_risk",
                help=(
                    "The model accepts integer values from 0 to 5. "
                    "Clinical definitions for individual scores "
                    "are not provided."
                )
            )

    # FORM ACTIONS

    left_space, calculate_col, reset_col, right_space = (
        st.columns([1, 2, 1.2, 1])
    )

    with calculate_col:

        submitted = st.form_submit_button(
            "Calculate Premium",
            type="primary",
            icon=":material/calculate:",
            use_container_width=True
        )

    with reset_col:

        st.form_submit_button(
            "Reset Form",
            type="secondary",
            icon=":material/refresh:",
            use_container_width=True,
            on_click=reset_form
        )


# ============================================================
# 10. ORIGINAL BACKEND INPUT DICTIONARY
# ============================================================

input_dict = {
    "Age": age,
    "Number of Dependants": number_of_dependants,
    "Income in Lakhs": income_lakhs,
    "Genetical Risk": genetical_risk,
    "Insurance Plan": insurance_plan,
    "Employment Status": employment_status,
    "Gender": gender,
    "Marital Status": marital_status,
    "BMI Category": bmi_category,
    "Smoking Status": smoking_status,
    "Region": region,
    "Medical History": medical_history
}


# ============================================================
# 11. PREDICTION EXECUTION
# ============================================================

if submitted:

    st.session_state.prediction_error = False
    st.session_state.prediction_result = None

    try:

        with st.spinner("Calculating your premium estimate..."):

            prediction = predict(input_dict)

            st.session_state.prediction_result = {

                "premium": prediction,

                "monthly_equivalent": prediction / 12,

                "plan": insurance_plan,

                "segment": (
                    "Age 25 or below"
                    if age <= 25
                    else "Age above 25"
                ),

                "model": (
                    "Linear Regression"
                    if age <= 25
                    else "XGBoost Regressor"
                )
            }

    except Exception as error:

        st.session_state.prediction_error = True

        print(f"PremiumPulse prediction error: {error}")


# ============================================================
# 12. EDUCATIONAL DISCLAIMER
# ============================================================

disclaimer = f"""
<div class="disclaimer">

    {info_icon}

    <span>
        Educational estimate.
        Actual insurance premiums may vary.
    </span>

</div>
"""


# ============================================================
# 13. PREDICTION RESULT
# ============================================================

if st.session_state.prediction_error:

    st.error(
        "Unable to calculate your premium estimate. "
        "Please check your inputs and try again."
    )

    st.html(disclaimer)


elif st.session_state.prediction_result is not None:

    result = st.session_state.prediction_result

    # Also supports results retained from the previous UI version.
    monthly_equivalent = result["premium"] / 12

    st.html(f"""
    <div class="result-card">

        <div class="result-heading">
            {success_icon}
            Prediction Result
        </div>

        <div class="result-grid">

            <div class="premium-panel">

                <div class="premium-label">
                    Estimated Annual Premium
                </div>

                <div class="premium-value">
                    ₹{result["premium"]:,}
                </div>

                <div class="monthly-equivalent">

                    Monthly Equivalent:
                    ₹{monthly_equivalent:,.2f}

                    <div class="monthly-caption">
                        Annual premium / 12
                    </div>

                </div>

            </div>

            <div class="details-panel">

                <div class="detail-row">

                    <span>Selected Plan</span>

                    <strong>
                        {result["plan"]}
                    </strong>

                </div>

                <div class="detail-row">

                    <span>Customer Segment</span>

                    <strong>
                        {result["segment"]}
                    </strong>

                </div>

                <div class="detail-row">

                    <span>Model Used</span>

                    <strong>
                        {result["model"]}
                    </strong>

                </div>

            </div>

        </div>

        {disclaimer}

    </div>
    """)


# ============================================================
# 14. EMPTY STATE
# ============================================================

else:

    st.html(f"""
    <div class="empty-card">

        <div class="empty-state">

            <div style="display:flex;justify-content:center;">
                {calculator_icon}
            </div>

            <div class="empty-title">
                Your premium estimate will appear here
            </div>

            <div class="empty-description">
                Enter your details and select
                Calculate Premium to get started.
            </div>

        </div>

        {disclaimer}

    </div>
    """)


# ============================================================
# 15. ABOUT PROJECT AND TECHNOLOGY STACK
# ============================================================

st.html("""
<div class="about-card">

    <div>

        <div class="about-title">
            About This Project
        </div>

        <div class="about-text">

            A machine learning application that predicts
            annual health insurance premiums based on
            personal, financial and health-related factors.

            The application uses Linear Regression for
            customers aged 25 or below and XGBoost for
            customers above 25.

        </div>

    </div>

    <div class="tech-stack">

        <div class="about-title">
            Technology Stack
        </div>

        <span class="tech-tag">Python</span>
        <span class="tech-tag">Streamlit</span>
        <span class="tech-tag">Scikit-learn</span>
        <span class="tech-tag">XGBoost</span>
        <span class="tech-tag">Pandas</span>
        <span class="tech-tag">Joblib</span>

    </div>

</div>
""")


# ============================================================
# 16. FOOTER
# ============================================================

st.html("""
<div class="footer">

    <span>
        <strong>PremiumPulse</strong>
        &nbsp;|&nbsp;
        Health Insurance Premium Prediction
    </span>

    <span>

        Developed by Kunal Sadhu

        &nbsp;|&nbsp;

        <a href="https://github.com/kunalsadhudata"
           target="_blank"
           rel="noopener noreferrer">

            GitHub Profile

        </a>

    </span>

</div>
""")
