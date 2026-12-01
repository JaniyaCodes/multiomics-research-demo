
import streamlit as st
import pandas as pd

# =========================================================
# PAGE CONFIGURATION
# =========================================================

st.set_page_config(
    page_title="Multi-Omics Cancer Classification",
    page_icon="🧬",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# =========================================================
# DESIGN
# =========================================================

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Playfair+Display:wght@500;600;700&display=swap');

:root {
    --pink: #C58FA8;
    --pink-light: #F8EDF2;
    --lilac: #A991C5;
    --lilac-light: #F1ECF7;
    --ink: #443849;
    --muted: #837789;
    --border: #E9DDE9;
}

.stApp {
    background: #FFF8F8;
    color: var(--ink);
    font-family: 'DM Sans', sans-serif;
}

.block-container {
    max-width: 1150px;
    padding-top: 2.5rem;
    padding-bottom: 4rem;
}

h1, h2, h3 {
    color: var(--ink) !important;
}

h1, h2 {
    font-family: 'Playfair Display', serif !important;
}

h1 {
    font-size: 3rem !important;
}

h2 {
    font-size: 2rem !important;
}

p, li {
    color: var(--muted);
    line-height: 1.8;
}

.eyebrow {
    color: #A17BB0;
    font-size: 11px;
    font-weight: 700;
    letter-spacing: 3px;
    text-transform: uppercase;
    margin-bottom: 12px;
}

.hero {
    background: linear-gradient(120deg, #F8EDF5, #FCEBED, #FFF5F4);
    border: 1px solid #EADCE8;
    border-radius: 24px;
    padding: 42px;
    margin: 10px 0 28px 0;
}

.hero h1 {
    margin: 0 0 12px 0;
    font-size: 43px !important;
    line-height: 1.15;
}

.hero p {
    max-width: 760px;
    font-size: 15px;
    color: #796685;
}

.tag {
    display: inline-block;
    background: rgba(255,255,255,.7);
    border: 1px solid #E7D5ED;
    color: #886D99;
    padding: 6px 12px;
    border-radius: 30px;
    font-size: 11px;
    margin: 4px 4px 0 0;
}

.section-label {
    color: #A17BB0;
    font-size: 11px;
    letter-spacing: 2px;
    font-weight: 700;
    text-transform: uppercase;
}

div[data-testid="stMetric"] {
    background: white;
    border: 1px solid var(--border);
    border-radius: 16px;
    padding: 18px;
}

div[data-testid="stMetricLabel"] {
    color: var(--muted);
}

div[data-testid="stMetricValue"] {
    color: var(--ink);
}

div[data-testid="stTabs"] button {
    color: #806D89;
    font-weight: 600;
}

div[data-testid="stTabs"] button[aria-selected="true"] {
    color: #A66F91;
    border-bottom-color: #C58FA8;
}

div[data-testid="stVerticalBlockBorderWrapper"] {
    background: white;
    border-color: var(--border);
    border-radius: 16px;
}

hr {
    border-color: var(--border);
}

footer {
    visibility: hidden;
}
</style>
""", unsafe_allow_html=True)


# =========================================================
# HERO
# =========================================================

st.markdown("""
<div class="hero">
    <div class="eyebrow">✧ MACHINE LEARNING · COMPUTATIONAL BIOLOGY ✧</div>
    <h1>Multi-Omics Cancer<br>Classification</h1>
    <p>
        Exploring how RNA expression, DNA methylation, and copy number
        variation can be integrated through neural networks to classify
        cancer types.
    </p>
    <span class="tag">Deep Learning</span>
    <span class="tag">Multi-Omics</span>
    <span class="tag">Neural Networks</span>
    <span class="tag">TCGA</span>
    <span class="tag">Ablation Study</span>
</div>
""", unsafe_allow_html=True)


# =========================================================
# NAVIGATION
# =========================================================

overview, ablation, architecture, training, conclusions = st.tabs([
    "Research Overview",
    "Ablation Study",
    "Model Architecture",
    "Training & Analysis",
    "Research Conclusions"
])


# =========================================================
# 1. RESEARCH OVERVIEW
# =========================================================

with overview:

    st.markdown('<div class="section-label">01 — THE RESEARCH</div>',
                unsafe_allow_html=True)
    st.header("Research Overview")

    st.write(
        "Cancer classification can benefit from examining multiple "
        "molecular data types. This project investigates whether combining "
        "different omics modalities improves cancer type classification."
    )

    st.divider()

    left, right = st.columns([1.15, 0.85], gap="large")

    with left:
        st.subheader("Research objective")
        st.write(
            "Develop and evaluate a late-fusion neural network using "
            "RNA expression, DNA methylation, and copy number variation "
            "data. Compare different modality combinations to understand "
            "their contributions to classification performance."
        )

        st.subheader("Dataset")
        st.write(
            "Multi-omics cancer data from The Cancer Genome Atlas (TCGA), "
            "accessed through UCSC Xena."
        )

    with right:
        st.subheader("Dataset split")

        c1, c2, c3 = st.columns(3)
        c1.metric("Training", "913")
        c2.metric("Validation", "228")
        c3.metric("Testing", "286")

        st.caption("Number of samples in each dataset split.")

    st.divider()

    st.subheader("Dataset & preprocessing")

    p1, p2 = st.columns(2, gap="large")

    with p1:
        with st.container(border=True):
            st.markdown("**Data modalities**")
            st.markdown("- RNA expression")
            st.markdown("- DNA methylation")
            st.markdown("- Copy number variation (CNV)")

    with p2:
        with st.container(border=True):
            st.markdown("**Preprocessing**")
            st.markdown("- Patient sample alignment across modalities")
            st.markdown("- TSV files converted to Parquet")
            st.markdown("- Feature alignment and dataset preparation")
            st.markdown("- Standardization before training")

    st.divider()

    st.subheader("Technology")

    st.markdown(
        "`Python`  ·  `PyTorch`  ·  `Pandas`  ·  "
        "`Neural Networks`  ·  `UCSC Xena`"
    )


# =========================================================
# 2. ABLATION STUDY
# =========================================================

with ablation:

    st.markdown('<div class="section-label">02 — EXPERIMENTAL COMPARISON</div>',
                unsafe_allow_html=True)
    st.header("Ablation Study")

    st.write(
        "An ablation study evaluates how different input modalities "
        "affect model performance by comparing multiple configurations."
    )

    results = pd.DataFrame({
        "Configuration": [
            "Full Model",
            "RNA Only",
            "RNA + Methylation",
            "RNA + CNV"
        ],
        "Accuracy": [97.55, 98.25, 97.90, 98.25],
        "Macro-F1": [78.79, 92.63, 80.77, 94.32]
    })

    st.subheader("Performance comparison")

    st.dataframe(
        results,
        hide_index=True,
        use_container_width=True,
        column_config={
            "Accuracy": st.column_config.NumberColumn(
                "Accuracy (%)",
                format="%.2f%%"
            ),
            "Macro-F1": st.column_config.NumberColumn(
                "Macro-F1 (%)",
                format="%.2f%%"
            )
        }
    )

    st.caption(
        "Reported test-set results. Values are percentages."
    )

    st.subheader("Accuracy")

    accuracy_chart = results.set_index("Configuration")[["Accuracy"]]
    st.bar_chart(
    
        accuracy_chart,
        color="#C58FA8",
        y_label="Accuracy (%)"
    )

    st.subheader("Macro-F1")

    f1_chart = results.set_index("Configuration")[["Macro-F1"]]
    st.bar_chart(
    
    f1_chart,
    color="#A991C5",
    y_label="Macro-F1 (%)"
    )
    st.divider()

    st.subheader("Key findings")

    f1, f2 = st.columns(2)

    with f1:
        with st.container(border=True):
            st.metric("Highest accuracy", "98.25%")
            st.write(
                "RNA Only and RNA + CNV achieved the highest "
                "reported accuracy."
            )

    with f2:
        with st.container(border=True):
            st.metric("Highest Macro-F1", "94.32%")
            st.write(
                "RNA + CNV achieved the strongest Macro-F1 "
                "among the evaluated configurations."
            )

    st.info(
        "RNA + CNV achieved the strongest balance of the reported "
        "accuracy and Macro-F1 results."
    )


# =========================================================
# 3. MODEL ARCHITECTURE
# =========================================================

with architecture:

    st.markdown('<div class="section-label">03 — MODEL DESIGN</div>',
                unsafe_allow_html=True)
    st.header("Model Architecture")

    st.write(
        "The project uses a late-fusion neural network. Each omics "
        "modality is processed through its own branch before learned "
        "representations are combined for classification."
    )

    st.divider()

    st.subheader("Late-fusion workflow")

    a, b, c = st.columns(3, gap="medium")

    with a:
        with st.container(border=True):
            st.markdown("**01 · RNA expression**")
            st.caption("Input modality")
            st.markdown("Gene expression features")

    with b:
        with st.container(border=True):
            st.markdown("**02 · DNA methylation**")
            st.caption("Input modality")
            st.markdown("Methylation features")

    with c:
        with st.container(border=True):
            st.markdown("**03 · CNV**")
            st.caption("Input modality")
            st.markdown("Copy number variation features")

    st.markdown(
        "<div style='text-align:center; color:#A17BB0; "
        "font-size:25px; padding:12px;'>↓ &nbsp; ↓ &nbsp; ↓</div>",
        unsafe_allow_html=True
    )

    x, y = st.columns(2, gap="medium")

    with x:
        with st.container(border=True):
            st.markdown("**Modality-specific branches**")
            st.write(
                "Separate neural network encoders learn "
                "representations from each data modality."
            )

    with y:
        with st.container(border=True):
            st.markdown("**Late fusion**")
            st.write(
                "Learned representations are combined before "
                "the final classification stage."
            )

    st.markdown(
        "<div style='text-align:center; color:#A17BB0; "
        "font-size:25px; padding:12px;'>↓</div>",
        unsafe_allow_html=True
    )

    with st.container(border=True):
        st.markdown("**Classification head**")
        st.write(
            "The combined representation is used to predict "
            "the cancer classification label."
        )

    st.caption(
        "Conceptual overview of the late-fusion approach used in the project."
    )


# =========================================================
# 4. TRAINING & ANALYSIS
# =========================================================

with training:

    st.markdown('<div class="section-label">04 — MODEL EVALUATION</div>',
                unsafe_allow_html=True)
    st.header("Training & Analysis")

    st.write(
        "The model configurations were trained and evaluated using "
        "separate training, validation, and test datasets."
    )

    st.divider()

    st.subheader("Evaluation approach")

    e1, e2 = st.columns(2, gap="large")

    with e1:
        with st.container(border=True):
            st.markdown("**Training**")
            st.write(
                "Model parameters were learned using the training split."
            )

    with e2:
        with st.container(border=True):
            st.markdown("**Validation & testing**")
            st.write(
                "Validation data supported model evaluation during "
                "development, while test data was used for the "
                "reported performance comparisons."
            )

    st.divider()

    st.subheader("Evaluation metrics")

    m1, m2 = st.columns(2, gap="large")

    with m1:
        st.markdown("**Accuracy**")
        st.write(
            "Measures the proportion of predictions that were "
            "correct across the test set."
        )

    with m2:
        st.markdown("**Macro-F1**")
        st.write(
            "Calculates the F1 score for each class and averages "
            "them equally, providing insight into performance "
            "across cancer classes."
        )

    st.divider()

    st.subheader("Experiment configurations")

    st.markdown("- Full model: RNA + methylation + CNV")
    st.markdown("- RNA only")
    st.markdown("- RNA + methylation")
    st.markdown("- RNA + CNV")

    st.caption(
        "Training histories, confusion matrices, and other experiment "
        "figures can be added here from the saved experiment outputs."
    )


# =========================================================
# 5. RESEARCH CONCLUSIONS
# =========================================================

with conclusions:

    st.markdown('<div class="section-label">05 — WHAT WE LEARNED</div>',
                unsafe_allow_html=True)
    st.header("Research Conclusions")

    st.write(
        "The ablation experiments demonstrate that the choice of "
        "omics modalities can influence classification performance."
    )

    st.divider()

    st.subheader("Key findings")

    with st.container(border=True):
        st.markdown("**01 · RNA expression was highly informative**")
        st.write(
            "The RNA-only configuration achieved 98.25% accuracy "
            "and a 92.63% Macro-F1 score."
        )

    with st.container(border=True):
        st.markdown("**02 · RNA + CNV performed strongest overall**")
        st.write(
            "The RNA + CNV configuration achieved 98.25% accuracy "
            "and the highest Macro-F1 score of 94.32%."
        )

    with st.container(border=True):
        st.markdown("**03 · Combining modalities requires evaluation**")
        st.write(
            "Adding more modalities did not automatically improve "
            "performance. Comparing configurations helped identify "
            "which combinations were most effective in these experiments."
        )

    st.divider()

    st.subheader("Takeaway")

    st.markdown("""
    <div class="hero">
        <div class="eyebrow">✧ RESEARCH TAKEAWAY ✧</div>
        <h2 style="font-size:29px !important;">
            More data does not always mean better predictions.
        </h2>
        <p>
            The experiments highlight the importance of evaluating
            individual data modalities and their combinations when
            developing multi-omics classification models.
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.subheader("Project links")

    st.markdown(
        "[View my GitHub fork](https://github.com/JaniyaCodes/"
        "multi-omics-cancer-classification)"
    )

    st.markdown(
        "[View the original team repository]"
        "(https://github.com/edwinkuruvila/multiomics_cancer_classification)"
    )


# =========================================================
# FOOTER
# =========================================================

st.divider()

st.markdown(
    """
    <div style="text-align:center; padding:15px 0 5px 0;">
        <p style="font-size:12px; color:#A18FA6;">
            MULTI-OMICS CANCER CLASSIFICATION
            &nbsp; · &nbsp; MACHINE LEARNING RESEARCH
        </p>
        <p style="font-size:11px; color:#B5A8B9;">
            Research showcase · Built with Python and Streamlit
        </p>
    </div>
    """,
    unsafe_allow_html=True
)
