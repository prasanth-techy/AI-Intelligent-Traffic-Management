import streamlit as st
import pandas as pd
import numpy as np

st.set_page_config(
    page_title="AI Traffic Management",
    page_icon="🚦",
    layout="wide"
)

st.title("🚦 AI-Based Intelligent Traffic Management System")
st.caption("YOLOv8 | OpenCV | Q-Learning | SUMO")

df = pd.read_csv("integrated_traffic_results.csv")
comparison = pd.read_csv("sumo_comparison.csv")
q_table = np.load("traffic_q_model.npy")

page = st.sidebar.radio(
    "Navigation",
    ["Traffic Monitoring", "Signal Prediction",
     "Performance Analysis", "About Project"]
)

if page == "Traffic Monitoring":

    st.header("Traffic Monitoring")

    frame = st.slider("Select Frame", 0, len(df)-1, 0)
    row = df.iloc[frame]

    c1, c2, c3, c4 = st.columns(4)

    c1.metric("Detected Vehicles", int(row["NS_Vehicles"]))
    c2.metric("Traffic Density", row["Traffic_Density"])
    c3.metric("Green Direction", row["Green_Direction"])
    c4.metric("Green Duration",
              f'{row["Recommended_Duration"]} sec')

    st.video("traffic_output.mp4")

    st.subheader("Traffic Demand Analysis")

    st.line_chart(
        df.set_index("Time_Seconds")[
            ["NS_Vehicles", "EW_Vehicles"]
        ]
    )

    st.caption("East-West vehicle counts are simulated.")

    st.subheader("Traffic Dataset")
    st.dataframe(df)

elif page == "Signal Prediction":

    st.header("Intelligent Traffic Signal Prediction")

    ns = st.slider("North-South Queue", 0, 30, 12)
    ew = st.slider("East-West Queue", 0, 30, 8)

    state = ns * 31 + ew
    action = int(np.argmax(q_table[state]))

    count = ns if action == 0 else ew
    duration = 15 if count <= 5 else 30 if count <= 15 else 60

    c1, c2 = st.columns(2)

    with c1:
        st.subheader("North-South")
        if action == 0:
            st.success("🟢 GREEN")
        else:
            st.error("🔴 RED")

    with c2:
        st.subheader("East-West")
        if action == 1:
            st.success("🟢 GREEN")
        else:
            st.error("🔴 RED")

    st.metric("Recommended Green Duration",
              f"{duration} seconds")

    st.subheader("Q-Values")

    st.bar_chart(pd.DataFrame({
        "Q-Value": q_table[state]
    }, index=["North-South", "East-West"]))

elif page == "Performance Analysis":

    st.header("Model Performance Evaluation")

    st.dataframe(comparison)

    st.subheader("Average Queue Comparison")
    st.bar_chart(comparison.set_index("Method")["Average_Queue"])

    st.subheader("Maximum Queue Comparison")
    st.bar_chart(comparison.set_index("Method")["Maximum_Queue"])

    st.subheader("Completed Trips Comparison")
    st.bar_chart(comparison.set_index("Method")["Completed_Trips"])

    fixed = comparison.loc[
        comparison["Method"] == "Fixed Signal",
        "Average_Queue"
    ].iloc[0]

    rl = comparison.loc[
        comparison["Method"] == "Q-Learning",
        "Average_Queue"
    ].iloc[0]

    if fixed > 0:
        reduction = (fixed - rl) / fixed * 100
        st.metric("Queue Reduction", f"{reduction:.2f}%")

else:

    st.header("About the Project")

    st.write("""
    This project integrates computer vision, deep learning,
    reinforcement learning and traffic simulation to
    demonstrate intelligent traffic signal management.
    """)

    st.write("Vehicle Detection: YOLOv8")
    st.write("Video Processing: OpenCV")
    st.write("Reinforcement Learning: Q-Learning")
    st.write("Traffic Simulation: SUMO")
    st.write("Application Interface: Streamlit")

    st.warning("Educational simulation prototype. Not intended for actual road signal control.")

st.sidebar.caption("AI & ML Engineering Mini Project")
