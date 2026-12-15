# 🚦 AI-Based Intelligent Traffic Management System

An intelligent traffic management prototype integrating Deep Learning, Computer Vision and Reinforcement Learning to optimize traffic signal decisions.

## Project Overview

This project uses YOLOv8 and OpenCV for vehicle detection and tracking, Q-Learning for intelligent signal selection, SUMO for traffic simulation and Streamlit for interactive visualization.

## Key Features

- Vehicle detection and tracking
- Traffic density classification
- Adaptive traffic signal recommendations
- Q-Learning-based signal selection
- Fixed versus intelligent signal comparison
- Interactive Streamlit dashboard
- Traffic performance visualization

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Programming |
| YOLOv8 | Vehicle detection |
| OpenCV | Video processing |
| NumPy | Numerical computation |
| Pandas | Data analysis |
| Q-Learning | Reinforcement learning |
| SUMO | Traffic simulation |
| Streamlit | Dashboard development |
| Google Colab | Model development |
| VS Code | Local deployment |

## System Architecture

Traffic Video → Vehicle Detection → Vehicle Tracking → Density Estimation → Hybrid Signal Prediction → Dashboard

SUMO independently evaluates the Q-Learning controller against fixed signal control.

## Performance Evaluation

| Metric | Fixed Signal | Q-Learning |
|---|---:|---:|
| Average Queue | 7.8383 | 7.4850 |
| Completed Trips | 306 | 298 |

The Q-Learning controller achieved a 4.51% reduction in average queue length in the tested simulation, although completed trips decreased by 2.61%.

## Dashboard Modules

1. Traffic Monitoring
2. Intelligent Traffic Signal Prediction
3. Model Performance Evaluation
4. About the Project

## Installation

Install the dashboard dependencies:

`python -m pip install -r requirements.txt`

Run the application:

`python -m streamlit run app.py`

Open http://localhost:8501 in your browser.

### Required Model and Video Assets

- `yolov8n.pt`: Pretrained YOLOv8 model available
  from Ultralytics.
- `traffic_output.mp4`: Processed traffic video
  generated using the project notebook.

Place these files in the project root directory
before running the complete dashboard.

The assets are excluded from this repository
pending redistribution permission.

## Dashboard Screenshots

### 1. Traffic Monitoring

![Traffic Monitoring](Screenshots/traffic_monitoring.png)

### 2. Intelligent Signal Prediction

![Signal Prediction](Screenshots/signal_prediction.png)

### 3. Model Performance Evaluation

![Performance Analysis](Screenshots/performance_analysis.png)

### 4. About the Project

![About Project](Screenshots/about_project.png)

## Limitations

This project is an educational simulation prototype. The video integration uses a simulated second traffic direction. Signal duration is rule-based, while signal direction is selected using Q-Learning.

The system is not intended for actual road signal control.

## Future Enhancements

- Live CCTV integration
- Multi-intersection optimization
- Emergency vehicle prioritization
- Deep reinforcement learning
- Evaluation across multiple traffic scenarios

## Author

**Prasanth H**

Artificial Intelligence and Machine Learning

## References

- [Ultralytics YOLO](https://docs.ultralytics.com/)
- [OpenCV](https://docs.opencv.org/)
- [SUMO](https://sumo.dlr.de/docs/)
- [Streamlit](https://docs.streamlit.io/)
- [Reinforcement Learning — Sutton and Barto](http://incompleteideas.net/book/the-book-2nd.html)