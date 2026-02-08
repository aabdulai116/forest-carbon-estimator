import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from io import BytesIO
import chardet

# --------------------------
# APP CONFIGURATION
# --------------------------
st.set_page_config(
    page_title="Forest Carbon Estimation Calculator 🌳",
    page_icon="🌲",
    layout="wide",
)


st.markdown(
    """
    <h1 style='text-align: center;'>🌳 Forest Carbon Estimation Calculator</h1>
    <p style='text-align: center; font-size: 18px; color:green; margin-bottom: 60px;'>
    Estimate the <b>Above-Ground Biomass (AGB)</b> and <b>Carbon Stock</b> of multiple trees 
    using standard allometric equations.<br>
    Upload or input your data below and visualize your results instantly.
    </p>
    """,
    unsafe_allow_html=True
)

# --------------------------
# CARBON CALCULATION FUNCTION
# --------------------------
def calculate_carbon_stock(diameter_cm, height_m, wood_density):
    agb = 0.0673 * ((wood_density * (diameter_cm ** 2) * height_m) ** 0.976)
    carbon_stock = agb * 0.47
    return agb, carbon_stock

# --------------------------
# INPUT SECTION
# --------------------------
st.subheader("🌿 Tree Data Input")


data_option = st.radio(
    "How would you like to provide your tree data?",
    ["Manual Entry", "Upload CSV"],
    horizontal=True
)


tree_data = []

if data_option == "Manual Entry":
    num_trees = st.number_input("Enter number of trees", min_value=1, step=1, value=1)

    with st.form("tree_input_form"):
        for i in range(num_trees):
            st.markdown(f"#### 🌲 Tree {i+1}")
            col1, col2, col3, col4 = st.columns(4)
            with col1:
                name = st.text_input(f"Name (Tree {i+1})", key=f"name_{i}")
            with col2:
                diameter = st.number_input(f"Diameter (cm)", min_value=1.0, key=f"diam_{i}")
            with col3:
                height = st.number_input(f"Height (m)", min_value=1.0, key=f"height_{i}")
            with col4:
                density = st.number_input(f"Wood Density (g/cm³)", min_value=0.1, key=f"density_{i}")

            tree_data.append({
                "Tree Name": name,
                "Diameter (cm)": diameter,
                "Height (m)": height,
                "Wood Density (g/cm³)": density,
            })

        submitted = st.form_submit_button("Calculate Carbon Stock 🌱")

elif data_option == "Upload CSV":
    st.info("Your CSV should have columns: Tree Name, Diameter (cm), Height (m), Wood Density (g/cm³)")
    uploaded_file = st.file_uploader("Upload CSV file", type=["csv"])

    if uploaded_file:
       
        # Read file bytes and detect encoding
        raw_data = uploaded_file.read()
        result = chardet.detect(raw_data)
        encoding = result['encoding']

        # Rewind the file pointer before reading again
        uploaded_file.seek(0)

        try:
            df = pd.read_csv(uploaded_file, encoding=encoding)
            submitted = True
            tree_data = df.to_dict(orient="records")
        except Exception as e:
            st.error(f"⚠️ Failed to read CSV file. Detected encoding: {encoding}. Error: {str(e)}")
            submitted = False
    else:
        submitted = False


# --------------------------
# CALCULATION SECTION
# --------------------------
if submitted and tree_data:
    df = pd.DataFrame(tree_data)

    # Normalize column names (remove spaces, lowercase, etc.)
    df.columns = df.columns.str.strip().str.lower()

    # Try to find the matching columns regardless of name variations
    try:
        diameter_col = next(c for c in df.columns if "diameter" in c)
        height_col = next(c for c in df.columns if "height" in c)
        density_col = next(c for c in df.columns if "density" in c)
    except StopIteration:
        st.error("⚠️ Missing one or more required columns: Diameter, Height, Wood Density.")
        st.stop()

    # Perform calculations
    df["Above-Ground Biomass (kg)"], df["Carbon Stock (kg C)"] = zip(
        *df.apply(lambda x: calculate_carbon_stock(
            x[diameter_col], x[height_col], x[density_col]
        ), axis=1)
    )

    # SUMMARY
    total_carbon = df["Carbon Stock (kg C)"].sum()
    avg_carbon = df["Carbon Stock (kg C)"].mean()

    st.divider()
    st.subheader("Summary Statistics")

    c1, c2 = st.columns(2)
    c1.metric("🌍 Total Carbon Stock (kg C)", f"{total_carbon:,.2f}")
    c2.metric("🌲 Average Carbon per Tree (kg C)", f"{avg_carbon:,.2f}")

    st.divider()
    st.subheader("🌾 Tree-wise Carbon Stock")
    st.dataframe(df, use_container_width=True)

    # Visualization
    st.subheader("Visualization")
    fig, ax = plt.subplots(figsize=(8, 4))
    labels = df["tree name"] if "tree name" in df.columns else df.index
    ax.bar(labels, df["Carbon Stock (kg C)"], color='forestgreen')
    ax.set_xlabel("Tree Species")
    ax.set_ylabel("Carbon Stock (kg C)")
    ax.set_title("Carbon Stock per Tree")

    # Rotate x-axis labels vertically
    plt.xticks(rotation=90)

    # Adjust layout so labels don't get cut off
    plt.tight_layout()
    st.pyplot(fig)


    # --------------------------
    # DOWNLOAD RESULTS
    # --------------------------
    csv = df.to_csv(index=False).encode('utf-8')

    # Generate filename based on uploaded file name or default
    if data_option == "Upload CSV" and uploaded_file is not None:
        base_name = uploaded_file.name.rsplit('.', 1)[0]
        output_filename = f"{base_name}_carbon_results.csv"
    else:
        output_filename = "forest_carbon_results.csv"

    st.download_button(
        label=f"Download Results as CSV",
        data=csv,
        file_name=output_filename,
        mime="text/csv",
    )


    st.success("✅ Calculation complete! You can download your results above.")
