import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestRegressor
from sklearn.preprocessing import StandardScaler
import logging

logger = logging.getLogger(__name__)

class DrillingPredictor:
    def __init__(self):
        self.energy_model = None
        self.emission_model = None
        self.efficiency_model = None
        self.scaler = StandardScaler()
        self.rock_properties = self._load_rock_properties()
        self._initialize_models()
    
    def _load_rock_properties(self):
        """Load rock properties data"""
        return {
            "shale": {"hardness": 45, "abrasiveness": 35, "density": 2.6},
            "sandstone": {"hardness": 65, "abrasiveness": 60, "density": 2.65},
            "limestone": {"hardness": 55, "abrasiveness": 40, "density": 2.7},
            "dolomite": {"hardness": 70, "abrasiveness": 50, "density": 2.85},
            "granite": {"hardness": 85, "abrasiveness": 75, "density": 2.75},
            "basalt": {"hardness": 80, "abrasiveness": 70, "density": 2.9}
        }
    
    def _initialize_models(self):
        """Initialize and train ML models"""
        try:
            # Generate synthetic training data
            training_data = self._generate_training_data()
            
            # Prepare features and targets
            X = training_data[['depth', 'pressure', 'drilling_speed', 'mud_weight', 
                             'bit_size', 'rpm', 'rock_hardness', 'rock_abrasiveness']]
            
            y_energy = training_data['energy_consumption']
            y_emissions = training_data['co2_emissions']
            y_efficiency = training_data['efficiency_score']
            
            # Scale features
            X_scaled = self.scaler.fit_transform(X)
            
            # Train models
            self.energy_model = RandomForestRegressor(n_estimators=50, random_state=42)
            self.energy_model.fit(X_scaled, y_energy)
            
            self.emission_model = RandomForestRegressor(n_estimators=50, random_state=42)
            self.emission_model.fit(X_scaled, y_emissions)
            
            self.efficiency_model = RandomForestRegressor(n_estimators=50, random_state=42)
            self.efficiency_model.fit(X_scaled, y_efficiency)
            
            logger.info("ML models trained successfully")
            
        except Exception as e:
            logger.error(f"Model initialization error: {str(e)}")
            # Create simple models as fallback
            self._create_fallback_models()
    
    def _create_fallback_models(self):
        """Create simple fallback models"""
        from sklearn.linear_model import LinearRegression
        
        self.energy_model = LinearRegression()
        self.emission_model = LinearRegression()
        self.efficiency_model = LinearRegression()
        
        # Train with minimal data
        X = np.array([[1000, 100, 50, 1.2, 12.25, 80, 50, 40]])
        y_energy = np.array([2000])
        y_emissions = np.array([1500])
        y_efficiency = np.array([70])
        
        self.energy_model.fit(X, y_energy)
        self.emission_model.fit(X, y_emissions)
        self.efficiency_model.fit(X, y_efficiency)
    
    def _generate_training_data(self, n_samples=1000):
        """Generate synthetic training data"""
        np.random.seed(42)
        
        data = []
        rock_types = list(self.rock_properties.keys())
        
        for _ in range(n_samples):
            rock_type = np.random.choice(rock_types)
            rock_props = self.rock_properties[rock_type]
            
            depth = np.random.uniform(1000, 5000)
            pressure = np.random.uniform(50, 300)
            drilling_speed = np.random.uniform(10, 100)
            mud_weight = np.random.uniform(1.0, 2.0)
            bit_size = np.random.uniform(8.5, 17.5)
            rpm = np.random.uniform(50, 150)
            
            # Calculate base energy consumption
            base_energy = (depth * pressure * rock_props['hardness'] / 1000 + 
                          drilling_speed * rpm * bit_size / 100)
            
            energy_consumption = base_energy * np.random.uniform(0.8, 1.2)
            co2_emissions = energy_consumption * 0.85 * np.random.uniform(0.7, 1.1)
            
            efficiency_score = (100 - (energy_consumption / 1000) - 
                              (co2_emissions / 100) + 
                              (drilling_speed / 2))
            efficiency_score = max(0, min(100, efficiency_score))
            
            data.append({
                'rock_type': rock_type,
                'depth': depth,
                'pressure': pressure,
                'drilling_speed': drilling_speed,
                'mud_weight': mud_weight,
                'bit_size': bit_size,
                'rpm': rpm,
                'rock_hardness': rock_props['hardness'],
                'rock_abrasiveness': rock_props['abrasiveness'],
                'energy_consumption': energy_consumption,
                'co2_emissions': co2_emissions,
                'efficiency_score': efficiency_score
            })
        
        return pd.DataFrame(data)
    
    def predict(self, rock_type: str, depth: float, pressure: float, 
                drilling_speed: float, mud_weight: float, bit_size: float, rpm: float):
        """Predict drilling outcomes"""
        try:
            if rock_type not in self.rock_properties:
                raise ValueError(f"Unknown rock type: {rock_type}")
            
            rock_props = self.rock_properties[rock_type]
            
            # Prepare input features
            features = np.array([[
                depth, pressure, drilling_speed, mud_weight, 
                bit_size, rpm, rock_props['hardness'], rock_props['abrasiveness']
            ]])
            
            # Scale features
            features_scaled = self.scaler.transform(features)
            
            # Make predictions
            energy = float(self.energy_model.predict(features_scaled)[0])
            emissions = float(self.emission_model.predict(features_scaled)[0])
            efficiency = float(self.efficiency_model.predict(features_scaled)[0])
            
            # Generate recommendations
            recommendations = self._generate_recommendations(
                energy, emissions, efficiency, drilling_speed, rpm
            )
            
            return {
                "energy_consumption": round(energy, 2),
                "co2_emissions": round(emissions, 2),
                "efficiency_score": round(max(0, min(100, efficiency)), 2),
                "recommendations": recommendations
            }
            
        except Exception as e:
            logger.error(f"Prediction error: {str(e)}")
            # Return fallback predictions
            return self._get_fallback_predictions(rock_type, depth)
    
    def _get_fallback_predictions(self, rock_type: str, depth: float):
        """Provide fallback predictions when models fail"""
        base_energy = depth * 0.8
        base_emissions = base_energy * 0.7
        
        return {
            "energy_consumption": round(base_energy, 2),
            "co2_emissions": round(base_emissions, 2),
            "efficiency_score": 65.0,
            "recommendations": ["Using fallback calculations. Check model initialization."]
        }
    
    def _generate_recommendations(self, energy: float, emissions: float, 
                                efficiency: float, speed: float, rpm: float):
        """Generate improvement recommendations"""
        recommendations = []
        
        if energy > 5000:
            recommendations.append("Consider reducing drilling speed or optimizing RPM to lower energy consumption")
        if emissions > 3000:
            recommendations.append("High emissions detected. Optimize parameters or consider alternative drilling fluid")
        if efficiency < 60:
            recommendations.append("Low efficiency. Adjust drilling parameters for better performance")
        if speed > 80:
            recommendations.append("High drilling speed may cause excessive wear. Consider moderate speed")
        if rpm > 120:
            recommendations.append("High RPM detected. Lower RPM may improve tool life and reduce energy")
        
        if not recommendations:
            recommendations.append("Parameters are well optimized. Maintain current settings")
        
        return recommendations