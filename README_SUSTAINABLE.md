# ♻️ Sustainable Resource Management System

A comprehensive object-oriented resource management system designed to simulate and track the consumption of renewable and non-renewable resources. This application helps organizations manage water, energy, and waste efficiently.

## 📋 Overview

This project implements a resource management simulation where multiple consumers can be assigned resources and track their usage. It supports three main resource types:
- **Water** - Renewable resource (municipal supply)
- **Energy/Electricity** - Non-renewable resource
- **Waste** - Capacity management for waste disposal

## 🏗️ Project Structure

```
sustainable_resource_management/
├── sustainable_resource_management.py    # Core OOP implementation
├── streamlit_sustainable.py              # Interactive web dashboard
├── requirements.txt                      # Project dependencies
├── README.md                             # This file
└── .gitignore                            # Git ignore file
```

## 🎯 Features

### Core System (OOP Implementation)
- **Resource Class Hierarchy**
  - Base `Resource` class with tracking capabilities
  - `WaterResource` for aquatic resources
  - `EnergyResource` for electrical power
  - `WasteResource` for waste management

- **Consumer Management**
  - Multiple consumers can be assigned resources
  - Track individual usage patterns
  - Generate consumption reports

- **Usage Tracking**
  - Real-time availability updates
  - Usage validation and error handling
  - Historical usage records

### Web Dashboard (Streamlit App)
- **📊 Dashboard** - Real-time resource status with visualizations
- **🔧 Resource Management** - Monitor and replenish resources
- **👥 Consumer Management** - Create consumers and record usage
- **📈 Usage Analytics** - Analyze consumption patterns by resource and consumer
- **📋 Reports** - Generate summary reports and export data

## 🚀 Installation

### Prerequisites
- Python 3.8 or higher
- pip (Python package installer)

### Step 1: Clone or Download the Repository

```bash
git clone https://github.com/yourusername/sustainable-resource-management.git
cd sustainable-resource-management
```

### Step 2: Install Dependencies

```powershell
pip install -r requirements.txt
```

### Step 3: Run the Streamlit App

```powershell
streamlit run streamlit_sustainable.py
```

The app will automatically open in your default browser at `http://localhost:8501`

## 📖 Usage Guide

### Dashboard Page
- View real-time status of all resources
- Monitor utilization percentages
- Check system health metrics

### Resource Management
- View detailed resource status
- Replenish resources when needed
- Track renewable vs. non-renewable resources

### Consumer Management
- Create new consumers with unique IDs
- Assign resources to consumers
- Record usage events
- View individual consumer usage records

### Usage Analytics
- Visualize consumption by resource type
- Analyze consumption by consumer
- View detailed usage history
- Identify consumption patterns

### Reports
- Generate comprehensive resource reports
- View consumer usage summaries
- Export data to CSV format

## 🏛️ Architecture

### Class Structure

```
Resource (Abstract Base)
├── WaterResource
├── EnergyResource
└── WasteResource

Consumer
├── consumer_id
├── assigned_resources[]
└── usage_record{}
```

### Key Methods

**Resource Class:**
- `update_availability(amount)` - Update resource availability
- `report_usage()` - Print resource usage report

**Consumer Class:**
- `assign_resource(resource)` - Assign resource to consumer
- `use_resource(resource, amount)` - Record resource usage
- `generate_usage_report()` - Display consumer usage report

## 📊 Example Workflow

1. **Initialize Resources**
   ```python
   water = WaterResource(10000, source="River Supply")
   energy = EnergyResource(5000, energy_type="Electricity")
   waste = WasteResource(3000, waste_type="Plastic")
   ```

2. **Create Consumers**
   ```python
   consumer1 = Consumer(1, "Factory A")
   consumer1.assign_resource(water)
   consumer1.assign_resource(energy)
   ```

3. **Record Usage**
   ```python
   consumer1.use_resource(water, 500)  # Use 500 units of water
   consumer1.generate_usage_report()
   ```

## 🔧 Configuration

### Customize Resource Limits
Edit the initial values in `streamlit_sustainable.py`:

```python
'Water': WaterResource(10000, source="River Supply"),      # Change 10000 to desired limit
'Electricity': EnergyResource(5000, energy_type="Electricity"),  # Change 5000
'Waste': WasteResource(3000, waste_type="Plastic")         # Change 3000
```

### Add New Resource Types
1. Create a new subclass in `sustainable_resource_management.py`
2. Add to resources dictionary in `streamlit_sustainable.py`
3. Update dashboard visualizations as needed

## 📈 Data Export

The system supports exporting reports to CSV format through the Reports page. This allows for:
- Further analysis in spreadsheet applications
- Integration with data analysis tools
- Long-term record keeping

## 🛠️ Development

### Running Tests
```powershell
python -m pytest
```

### Code Style
This project follows PEP 8 guidelines for Python code formatting.

## 🐛 Troubleshooting

**App not loading?**
- Ensure all dependencies are installed: `pip install -r requirements.txt`
- Check Python version: `python --version` (should be 3.8+)

**"Module not found" error?**
- Reinstall requirements: `pip install --upgrade -r requirements.txt`
- Verify you're in the correct directory

**Port already in use?**
- Change Streamlit port: `streamlit run streamlit_sustainable.py --server.port 8502`

## 📝 License

This project is open source and available under the MIT License.

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request with improvements.

## 📧 Contact

For questions or suggestions, please open an issue on GitHub.

## 🎓 Educational Purpose

This project demonstrates:
- Object-Oriented Programming (OOP) principles
- Class inheritance and polymorphism
- State management in web applications
- Data visualization and analytics
- Sustainable resource management concepts

---

**Last Updated:** February 2026

Made with ❤️ for sustainable resource management
