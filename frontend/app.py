import streamlit as st
import requests
import pandas as pd
import plotly.graph_objects as go
import plotly.express as px
import os

# Configuration
st.set_page_config(
    page_title="EcoDrillSim - Sustainable Drilling Simulator",
    page_icon="🛢️",
    layout="wide"
)

# API configuration
API_BASE_URL = os.getenv("API_BASE_URL", "http://localhost:8000")

class EcoDrillSimApp:
    def __init__(self):
        self.setup_sidebar()
    
    def setup_sidebar(self):
        """Setup sidebar navigation"""
        st.sidebar.title("EcoDrillSim")
        st.sidebar.markdown("AI-Powered Sustainable Drilling Simulator")
        
        self.app_mode = st.sidebar.selectbox(
            "Navigation",
            ["Dashboard", "Scenario Simulator", "Parameter Optimization", "AI Assistant"]
        )
        
        st.sidebar.markdown("---")
        st.sidebar.info(
            "Reduce emissions by 50-60% through AI-optimized drilling parameters."
        )
    
    def run(self):
        """Main application runner"""
        st.title("🛢️ EcoDrillSim - Sustainable Drilling Simulator")
        
        if self.app_mode == "Dashboard":
            self.show_dashboard()
        elif self.app_mode == "Scenario Simulator":
            self.show_scenario_simulator()
        elif self.app_mode == "Parameter Optimization":
            self.show_optimization()
        elif self.app_mode == "AI Assistant":
            self.show_ai_assistant()
    
    def show_dashboard(self):
        """Main dashboard"""
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            st.metric("Emission Reduction", "52%", "-18%")
        with col2:
            st.metric("Energy Savings", "45%", "-12%")
        with col3:
            st.metric("Efficiency Gain", "29%", "+8%")
        with col4:
            st.metric("Cost Savings", "37%", "-15%")
        
        st.markdown("---")
        
        # Quick simulation
        st.subheader("Quick Simulation")
        quick_col1, quick_col2, quick_col3 = st.columns(3)
        
        with quick_col1:
            rock_type = st.selectbox("Rock Type", ["shale", "sandstone", "limestone", "dolomite", "granite", "basalt"])
        with quick_col2:
            depth = st.slider("Depth (m)", 1000, 5000, 2500)
        with quick_col3:
            drilling_speed = st.slider("Drilling Speed (m/h)", 10, 100, 50)
        
        if st.button("Run Quick Simulation", type="primary"):
            with st.spinner("Simulating..."):
                try:
                    scenario = {
                        "rock_type": rock_type,
                        "depth": depth,
                        "pressure": 120.0,
                        "drilling_speed": drilling_speed,
                        "mud_weight": 1.4,
                        "bit_size": 12.25,
                        "rpm": 85.0
                    }
                    
                    response = requests.post(f"{API_BASE_URL}/predict", json=scenario)
                    if response.status_code == 200:
                        results = response.json()
                        self.display_results(results)
                    else:
                        st.error("Simulation failed - Backend not responding")
                except Exception as e:
                    st.error(f"Error: {str(e)}")
    
    def show_scenario_simulator(self):
        """Detailed scenario simulator"""
        st.header("Drilling Scenario Simulator")
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.subheader("Drilling Parameters")
            rock_type = st.selectbox("Rock Type", 
                                   ["shale", "sandstone", "limestone", "dolomite", "granite", "basalt"],
                                   key="sim_rock")
            depth = st.number_input("Depth (m)", min_value=500, max_value=10000, value=2500)
            pressure = st.slider("Formation Pressure (bar)", 50, 500, 120)
            drilling_speed = st.slider("Drilling Speed (m/h)", 10, 150, 50)
        
        with col2:
            st.subheader("Equipment Parameters")
            mud_weight = st.slider("Mud Weight (sg)", 1.0, 2.5, 1.4, 0.1)
            bit_size = st.selectbox("Bit Size (inches)", [8.5, 9.875, 10.625, 12.25, 14.75, 17.5])
            rpm = st.slider("RPM", 50, 200, 85)
        
        if st.button("Run Detailed Simulation", type="primary"):
            with st.spinner("Running simulation..."):
                try:
                    scenario = {
                        "rock_type": rock_type,
                        "depth": depth,
                        "pressure": pressure,
                        "drilling_speed": drilling_speed,
                        "mud_weight": mud_weight,
                        "bit_size": bit_size,
                        "rpm": rpm
                    }
                    
                    response = requests.post(f"{API_BASE_URL}/predict", json=scenario)
                    if response.status_code == 200:
                        results = response.json()
                        self.display_detailed_results(results, scenario)
                    else:
                        st.error("Simulation failed - Backend not responding")
                except Exception as e:
                    st.error(f"Error: {str(e)}")
    
    def show_optimization(self):
        """Parameter optimization interface"""
        st.header("Parameter Optimization")
        
        col1, col2 = st.columns(2)
        
        with col1:
            rock_type = st.selectbox("Rock Type", 
                                   ["shale", "sandstone", "limestone", "dolomite", "granite", "basalt"],
                                   key="opt_rock")
            depth = st.number_input("Target Depth (m)", min_value=500, max_value=10000, value=3000, key="opt_depth")
        
        with col2:
            target_efficiency = st.slider("Target Efficiency Score", 50, 95, 80)
            max_emissions = st.slider("Maximum CO2 Emissions (kg)", 500, 5000, 2000)
        
        if st.button("Find Optimal Parameters", type="primary"):
            with st.spinner("Optimizing parameters..."):
                try:
                    optimization_request = {
                        "rock_type": rock_type,
                        "depth": depth,
                        "target_efficiency": target_efficiency,
                        "max_emissions": max_emissions
                    }
                    
                    response = requests.post(f"{API_BASE_URL}/optimize", json=optimization_request)
                    if response.status_code == 200:
                        results = response.json()
                        self.display_optimization_results(results)
                    else:
                        st.error("Optimization failed - Backend not responding")
                except Exception as e:
                    st.error(f"Error: {str(e)}")
    
    def show_ai_assistant(self):
        """AI Assistant interface"""
        st.header("AI Drilling Assistant")
        
        # Initialize chat history
        if "messages" not in st.session_state:
            st.session_state.messages = []
        
        # Display chat messages
        for message in st.session_state.messages:
            with st.chat_message(message["role"]):
                st.markdown(message["content"])
        
        # Chat input
        if prompt := st.chat_input("Ask about drilling optimization, sustainability, or parameters..."):
            # Add user message to chat history
            st.session_state.messages.append({"role": "user", "content": prompt})
            with st.chat_message("user"):
                st.markdown(prompt)
            
            # Get AI response
            with st.chat_message("assistant"):
                with st.spinner("Thinking..."):
                    try:
                        response = requests.post(f"{API_BASE_URL}/chat", 
                                               json={"message": prompt})
                        if response.status_code == 200:
                            ai_response = response.json()
                            st.markdown(ai_response["response"])
                            
                            st.session_state.messages.append(
                                {"role": "assistant", "content": ai_response["response"]}
                            )
                        else:
                            st.error("Failed to get response from assistant")
                    except Exception as e:
                        st.error(f"Error: {str(e)}")
    
    def display_results(self, results):
        """Display simulation results"""
        st.subheader("Simulation Results")
        
        col1, col2, col3 = st.columns(3)
        
        with col1:
            st.metric("Energy Consumption", f"{results['energy_consumption']:,.0f} kWh")
        with col2:
            st.metric("CO2 Emissions", f"{results['co2_emissions']:,.0f} kg")
        with col3:
            st.metric("Efficiency Score", f"{results['efficiency_score']}%")
        
        # Recommendations
        st.subheader("Recommendations")
        for rec in results['recommendations']:
            st.info(f"💡 {rec}")
    
    def display_detailed_results(self, results, scenario):
        """Display detailed simulation results with charts"""
        self.display_results(results)
        
        # Create comparison charts
        st.subheader("Performance Analysis")
        
        col1, col2 = st.columns(2)
        
        with col1:
            # Energy vs Emissions scatter
            fig = px.scatter(
                x=[results['energy_consumption']],
                y=[results['co2_emissions']],
                title="Energy vs Emissions",
                labels={'x': 'Energy (kWh)', 'y': 'CO2 (kg)'}
            )
            st.plotly_chart(fig, use_container_width=True)
        
        with col2:
            # Efficiency gauge
            fig = go.Figure(go.Indicator(
                mode = "gauge+number+delta",
                value = results['efficiency_score'],
                domain = {'x': [0, 1], 'y': [0, 1]},
                title = {'text': "Efficiency Score"},
                gauge = {
                    'axis': {'range': [None, 100]},
                    'bar': {'color': "darkblue"},
                    'steps': [
                        {'range': [0, 60], 'color': "red"},
                        {'range': [60, 80], 'color': "yellow"},
                        {'range': [80, 100], 'color': "green"}
                    ]
                }
            ))
            st.plotly_chart(fig, use_container_width=True)
    
    def display_optimization_results(self, results):
        """Display optimization results"""
        st.subheader("Optimized Parameters")
        
        optimized = results['optimized_parameters']
        improvements = results['improvement_metrics']
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.write("**Recommended Parameters:**")
            st.write(f"- Drilling Speed: {optimized['drilling_speed']} m/h")
            st.write(f"- Pressure: {optimized['pressure']} bar")
            st.write(f"- Mud Weight: {optimized['mud_weight']} sg")
            st.write(f"- Bit Size: {optimized['bit_size']} inches")
            st.write(f"- RPM: {optimized['rpm']}")
        
        with col2:
            st.write("**Expected Outcomes:**")
            st.write(f"- Energy: {optimized['predicted_energy']:,.0f} kWh")
            st.write(f"- Emissions: {optimized['predicted_emissions']:,.0f} kg")
            st.write(f"- Efficiency: {optimized['predicted_efficiency']}%")
        
        st.subheader("Improvement Metrics")
        imp_col1, imp_col2, imp_col3 = st.columns(3)
        
        with imp_col1:
            st.metric("Energy Reduction", f"{improvements['energy_reduction']}%")
        with imp_col2:
            st.metric("Emission Reduction", f"{improvements['emission_reduction']}%")
        with imp_col3:
            st.metric("Efficiency Improvement", f"{improvements['efficiency_improvement']}%")

# Run the application
if __name__ == "__main__":
    app = EcoDrillSimApp()
    app.run()