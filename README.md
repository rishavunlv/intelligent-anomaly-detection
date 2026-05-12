# AI Ops Anomaly Detection Platform with Explainable AI

## Overview

An enterprise-grade anomaly detection platform that integrates machine learning with explainable AI to identify and interpret abnormal patterns in system data. This solution combines Isolation Forest for detection with a local Large Language Model (LLM) to provide human-readable explanations, enabling faster incident response and informed decision-making.

## Key Features

- **Advanced Anomaly Detection**: Isolation Forest algorithm for unsupervised anomaly identification
- **Synthetic Data Generation**: Realistic test scenarios with configurable normal and anomalous patterns
- **Explainable AI Integration**: Local LLM-powered explanations via Ollama for model transparency
- **Interactive Dashboard**: Real-time visualization and monitoring interface built with Streamlit
- **Comprehensive Insights**: Automated anomaly summarization and severity assessment

## System Architecture

```
┌──────────────────┐
│  Data Generation │
│   (Synthetic)    │
└────────┬─────────┘
         │
         ▼
┌──────────────────────────┐
│  ML Pipeline             │
│  (Isolation Forest)      │
└────────┬─────────────────┘
         │
         ▼
┌──────────────────────────┐
│  Anomaly Detection       │
│  Classification          │
└────────┬─────────────────┘
         │
    ┌────┴────┐
    │          │
    ▼          ▼
  Normal    Anomaly
    │          │
    │          └──────────┐
    │                     │
    │          ┌──────────▼─────────┐
    │          │  LLM Explainer     │
    │          │  (Ollama)          │
    │          └──────────┬─────────┘
    │                     │
    └─────────────┬───────┘
                  │
                  ▼
         ┌────────────────────┐
         │  Streamlit UI      │
         │  Real-time Display │
         └────────────────────┘
```

## Technology Stack

| Component | Technology |
|-----------|-----------|
| Language | Python 3.8+ |
| ML Framework | Scikit-learn (Isolation Forest) |
| Data Processing | Pandas, NumPy |
| Dashboard | Streamlit |
| LLM Engine | Ollama (Mistral) |
| Environment | Virtual Environment |

## Screenshots

### Anomaly Detection Dashboard

![Anomaly Detection Dashboard](anamoly_detection.png)

### AI Anomaly Detection Results

![AI Anomaly Detection Results](anamoly_detection_ai_result.png)

## Getting Started

### Prerequisites

- Python 3.8 or higher
- [Ollama](https://ollama.ai) installed and running
- 2GB+ RAM recommended

### Installation

1. **Clone the repository**

```bash
git clone https://github.com/YOUR_USERNAME/aiops-anomaly-platform.git
cd aiops-anomaly-platform
```

2. **Set up Python virtual environment**

```bash
python3 -m venv venv
source venv/bin/activate
```

3. **Install dependencies**

```bash
pip install -r requirements.txt
```

### Running the Application

1. **Start Ollama service** (in a separate terminal)

```bash
ollama run mistral
```

2. **Launch the Streamlit dashboard**

```bash
streamlit run frontend/streamlit_app.py
```

3. **Access the application**

Open your browser and navigate to:
```
http://localhost:8501
```

## How It Works

The platform operates through a five-stage pipeline:

1. **Data Generation**: Creates synthetic system data with realistic normal patterns and injected anomalies
2. **Feature Engineering**: Processes and normalizes data for model consumption
3. **Anomaly Detection**: Applies Isolation Forest algorithm to identify outliers
4. **Classification**: Segments results into Normal and Anomalous categories
5. **Explainability**: Generates LLM-powered explanations for detected anomalies
6. **Visualization**: Presents results through an interactive dashboard

## Use Cases

### AIOps Monitoring
Automatically detect and explain anomalies in system metrics, logs, and performance indicators, reducing mean time to detection (MTTD) and enabling proactive incident management.

### Performance Analysis
Identify unusual patterns in application behavior, infrastructure metrics, and resource utilization for root cause analysis.

### Quality Assurance
Detect anomalies in test execution metrics and system behavior during quality assurance processes.

## Future Roadmap

- [ ] Real-time streaming data integration (Kafka, Kinesis)
- [ ] Multi-model ensemble (PCA, Autoencoders, LSTM)
- [ ] Advanced alerting system (Email, Slack, PagerDuty)
- [ ] Model performance tracking and evaluation metrics
- [ ] Cloud deployment (AWS, Azure, GCP)
- [ ] REST API for integration with external systems
- [ ] Historical anomaly tracking and trend analysis

## Project Structure

```
ai-anomaly-detector/
├── backend/
│   ├── app/
│   │   ├── anomaly.py          # Core detection logic
│   │   ├── llm_explainer.py    # LLM integration
│   │   ├── main.py             # Backend entry point
│   │   └── test_anomaly.py     # Unit tests
│   └── __pycache__/
├── frontend/
│   └── streamlit_app.py        # Dashboard UI
├── data/                       # Data directory
├── models/                     # Trained models
├── requirements.txt            # Python dependencies
└── README.md
```

## Configuration

Key parameters can be adjusted in the application configuration:

- **Contamination Rate**: Percentage of data expected to be anomalies (default: 0.05)
- **Feature Set**: Select which metrics to include in analysis
- **LLM Model**: Choose Ollama model (Mistral, Llama2, etc.)
- **Visualization Settings**: Customize dashboard appearance and update frequency

## Contributing

Contributions are welcome! Please follow these guidelines:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## Support

For issues, questions, or suggestions, please open an issue on the GitHub repository.

## License

This project is licensed under the MIT License - see the LICENSE file for details.

## Acknowledgments

- Scikit-learn community for the Isolation Forest algorithm
- Ollama team for enabling local LLM inference
- Streamlit team for the exceptional dashboard framework
