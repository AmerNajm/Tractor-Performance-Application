import streamlit as st
import pandas as pd
import plotly.express as px
from io import BytesIO

# -----------------------------
# Section Defaults
# -----------------------------
defaults = {
    "tractor": {"engine_power": 100, "load_factor": 0.8, "hours": 8, "svfc": 0.24, "fuel_price": 1.2},
    "draft": {"implement": "Plow", "width": 2, "speed": 6, "soil_resistance": 5},
    "machine": {"field_area": 10, "speed": 6, "width": 2, "efficiency": 75},
    "costs": {"labor": 15, "ownership": 10},
    "reliability": {"mtbf": 100, "repair_time": 5},
    "working_days": {"season_days": 30, "weather_risk": 20},
    "timeliness": {"crop_value": 500, "delay_days": 3}
}

# -----------------------------
# Calculation Functions
# -----------------------------
def tractor_performance(engine_power, load_factor, hours, svfc, fuel_price):
    energy_output = engine_power * load_factor * hours
    fuel_consumption = energy_output * svfc
    fuel_cost = fuel_consumption * fuel_price
    return energy_output, fuel_consumption, fuel_cost

def draft_power(width, speed, soil_resistance):
    draft_force = width * soil_resistance
    pto_power = (draft_force * speed) / 3.6
    return draft_force, pto_power

def machine_performance(field_area, speed, width, efficiency):
    efc = (speed * width * (efficiency / 100)) / 10
    time_required = field_area / efc if efc > 0 else None
    return efc, time_required

def costs_of_use(fuel_cost, labor, ownership, hours, field_area, time_required):
    hourly_cost = fuel_cost + labor + ownership
    per_hectare_cost = (hourly_cost * time_required) / field_area if field_area > 0 else None
    return hourly_cost, per_hectare_cost

def reliability(mtbf, repair_time):
    availability = mtbf / (mtbf + repair_time)
    return availability * 100

def working_days(season_days, weather_risk):
    return season_days * (1 - weather_risk / 100)

def timeliness(crop_value, delay_days):
    delay_factor = 0.01 * delay_days
    return crop_value * delay_factor

# -----------------------------
# Streamlit UI
# -----------------------------
st.title("🚜 Agricultural Machinery Management Dashboard")
st.write("Based on ASABE Agricultural Machinery Management Data")

# Tractor Performance
with st.expander("Tractor Performance"):
    engine_power = st.number_input("Engine Power (kW)", value=defaults["tractor"]["engine_power"])
    load_factor = st.slider("Load Factor", 0.0, 1.0, defaults["tractor"]["load_factor"])
    hours = st.number_input("Hours of Operation", value=defaults["tractor"]["hours"])
    svfc = st.number_input("SVFC (L/kWh)", value=defaults["tractor"]["svfc"])
    fuel_price = st.number_input("Fuel Price", value=defaults["tractor"]["fuel_price"])
    energy_output, fuel_consumption, fuel_cost = tractor_performance(engine_power, load_factor, hours, svfc, fuel_price)
    st.write(f"Energy Output: {energy_output:.2f} kWh")
    st.write(f"Fuel Consumption: {fuel_consumption:.2f} L")
    st.write(f"Fuel Cost: {fuel_cost:.2f}")

# Draft and Power Requirements
with st.expander("Draft and Power Requirements"):
    implement = st.selectbox("Implement Type", ["Plow", "Harrow", "Planter"], index=0)
    width = st.number_input("Width (m)", value=defaults["draft"]["width"])
    speed = st.number_input("Speed (km/h)", value=defaults["draft"]["speed"])
    soil_resistance = st.number_input("Soil Resistance (kN/m)", value=defaults["draft"]["soil_resistance"])
    draft_force, pto_power = draft_power(width, speed, soil_resistance)
    st.write(f"Draft Force: {draft_force:.2f} kN")
    st.write(f"PTO Power: {pto_power:.2f} kW")

# Machine Performance
with st.expander("Machine Performance"):
    field_area = st.number_input("Field Area (ha)", value=defaults["machine"]["field_area"])
    efficiency = st.number_input("Field Efficiency (%)", value=defaults["machine"]["efficiency"])
    efc, time_required = machine_performance(field_area, speed, width, efficiency)
    st.write(f"Effective Field Capacity: {efc:.2f} ha/h")
    st.write(f"Time Required: {time_required:.2f} h")

# Costs of Use
with st.expander("Costs of Use"):
    labor = st.number_input("Labor Cost per Hour", value=defaults["costs"]["labor"])
    ownership = st.number_input("Ownership Cost per Hour", value=defaults["costs"]["ownership"])
    hourly_cost, per_hectare_cost = costs_of_use(fuel_cost, labor, ownership, hours, field_area, time_required)
    st.write(f"Hourly Operating Cost: {hourly_cost:.2f}")
    st.write(f"Cost per Hectare: {per_hectare_cost:.2f}")

# Reliability
with st.expander("Reliability"):
    mtbf = st.number_input("Mean Time Between Failures (hrs)", value=defaults["reliability"]["mtbf"])
    repair_time = st.number_input("Repair Time (hrs)", value=defaults["reliability"]["repair_time"])
    availability = reliability(mtbf, repair_time)
    st.write(f"Availability: {availability:.2f}%")

# Working Days
with st.expander("Working Days"):
    season_days = st.number_input("Seasonal Window (days)", value=defaults["working_days"]["season_days"])
    weather_risk = st.number_input("Weather Risk (%)", value=defaults["working_days"]["weather_risk"])
    available_days = working_days(season_days, weather_risk)
    st.write(f"Available Working Days: {available_days:.2f}")

# Timeliness
with st.expander("Timeliness"):
    crop_value = st.number_input("Crop Value per ha", value=defaults["timeliness"]["crop_value"])
    delay_days = st.number_input("Delay Days", value=defaults["timeliness"]["delay_days"])
    timeliness_cost = timeliness(crop_value, delay_days)
    st.write(f"Timeliness Cost: {timeliness_cost:.2f}")

# Download Results
results = {
    "Energy Output (kWh)": energy_output,
    "Fuel Consumption (L)": fuel_consumption,
    "Fuel Cost": fuel_cost,
    "Draft Force (kN)": draft_force,
    "PTO Power (kW)": pto_power,
    "Effective Field Capacity (ha/h)": efc,
    "Time Required (h)": time_required,
    "Hourly Operating Cost": hourly_cost,
    "Cost per Hectare": per_hectare_cost,
    "Availability (%)": availability,
    "Available Working Days": available_days,
    "Timeliness Cost": timeliness_cost
}
df = pd.DataFrame([results])
buffer = BytesIO()
with pd.ExcelWriter(buffer, engine='xlsxwriter') as writer:
    df.to_excel(writer, index=False, sheet_name='Results')
st.download_button("Download Results as Excel", data=buffer.getvalue(), file_name="machinery_management.xlsx", mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet")