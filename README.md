# 🪴 Forest Carbon Estimation Calculator

## Overview
The **Forest Carbon Estimation Calculator** is an interactive Streamlit web app designed to estimate **Above-Ground Biomass (AGB)** and **Carbon Stock** of trees based on measurable attributes such as diameter and height.  
It provides researchers, forestry professionals, and environmental data enthusiasts with an intuitive way to **quantify carbon storage in forests**, supporting sustainability and climate action projects.

---


## Live Demo

**Try the app live here:** [Forest Carbon Estimation Calculator](https://forest-carbon-estimator.streamlit.app/)

---

## Features
-  **Upload CSV or Enter Data Manually** — estimate carbon from your dataset or direct input.  
-  **Automatic AGB and Carbon Computation** using standard allometric equations.  
-  **Interactive Visualization** — displays summary metrics and plots for uploaded data.  
-  **Download Results** as a CSV file.  
-  **Beautiful, Responsive Interface** with custom green-themed styling.  
-  **Lightweight & Fast** — powered by Streamlit.

---

## Scientific Basis

The calculator uses the generalized allometric equation:

\[
AGB = 0.0673 × (ρ × D² × H)^{0.976}
\]

where:
- **AGB** = Above-Ground Biomass (kg)  
- **ρ (rho)** = Wood density (g/cm³)  
- **D** = Diameter at breast height (cm)  
- **H** = Tree height (m)

Carbon stock is estimated as:

\[
C = 0.47 × AGB
\]

---

## Installation Guide

### 1️⃣ Clone the repository
```bash
git clone https://github.com/<your-username>/forest-carbon-estimation-calculator.git
cd forest-carbon-estimation-calculator
```

### 2️⃣ Create and activate a virtual environment
```bash
python -m venv venv
venv\Scripts\activate    # on Windows
source venv/bin/activate # on macOS/Linux
```

### 3️⃣ Install dependencies
```bash
pip install -r requirements.txt
```

If you don’t have a requirements file yet, here’s a starter list:
```text
streamlit
pandas
numpy
matplotlib
```

### 4️⃣ Run the Streamlit app
```bash
streamlit run app.py
```

---

## Project Structure
```
📁 forest-carbon-estimation-calculator/
│
├── app.py                     # Main Streamlit application
├── requirements.txt            # Dependencies
├── README.md                   # Project documentation

```



## Technologies Used
- **Python 3.9+**
- **Streamlit** — web app framework  
- **Pandas** — data manipulation  
- **NumPy** — numerical computation  
- **Matplotlib** — visualization  

---

## Example CSV Format
| Tree_ID | Diameter_cm | Height_m | Wood_Density_gcm3 |
|----------|-------------|-----------|------------------|
| 1 | 35.6 | 12.3 | 0.62 |
| 2 | 22.1 | 10.5 | 0.58 |
| 3 | 42.4 | 15.7 | 0.70 |

---

## Output
After processing your data, the app provides:
- AGB and Carbon values for each record  
- Mean and total carbon stock  
- Downloadable `.csv` report

---

## Future Improvements
- Integration with GIS (GeoPandas) for spatial carbon mapping  
- Inclusion of Below-Ground Biomass (BGB)  
- Cloud-based data storage  
- API endpoint for programmatic access  

---

## Author
**Abdulai Amos**  
🌍 Environmental Software Developer  
📧 [email me](mailto:Abdulaiamos716@outlook.com)  


---

## License
This project is licensed under the **MIT License** — feel free to use, modify, and distribute it with attribution.
