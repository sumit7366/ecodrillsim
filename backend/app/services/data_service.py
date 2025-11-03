from typing import Dict, Any, List

class DataService:
    def __init__(self):
        self.rock_properties = self._load_rock_properties()
        self.preset_scenarios = self._load_preset_scenarios()
    
    def _load_rock_properties(self):
        """Load rock properties data"""
        return {
            "shale": {
                "hardness": 45,
                "abrasiveness": 35,
                "density": 2.6,
                "description": "Soft sedimentary rock, requires moderate parameters"
            },
            "sandstone": {
                "hardness": 65,
                "abrasiveness": 60,
                "density": 2.65,
                "description": "Medium-hard sedimentary rock, abrasive"
            },
            "limestone": {
                "hardness": 55,
                "abrasiveness": 40,
                "density": 2.7,
                "description": "Medium-hard carbonate rock"
            },
            "dolomite": {
                "hardness": 70,
                "abrasiveness": 50,
                "density": 2.85,
                "description": "Hard carbonate rock"
            },
            "granite": {
                "hardness": 85,
                "abrasiveness": 75,
                "density": 2.75,
                "description": "Very hard igneous rock, highly abrasive"
            },
            "basalt": {
                "hardness": 80,
                "abrasiveness": 70,
                "density": 2.9,
                "description": "Hard volcanic rock, abrasive"
            }
        }
    
    def _load_preset_scenarios(self):
        """Load preset drilling scenarios"""
        return [
            {
                "name": "Shale - Standard",
                "rock_type": "shale",
                "depth": 2500,
                "pressure": 120,
                "drilling_speed": 50,
                "mud_weight": 1.4,
                "bit_size": 12.25,
                "rpm": 85
            },
            {
                "name": "Sandstone - High Efficiency",
                "rock_type": "sandstone",
                "depth": 1800,
                "pressure": 90,
                "drilling_speed": 45,
                "mud_weight": 1.3,
                "bit_size": 10.625,
                "rpm": 95
            }
        ]
    
    def get_rock_properties(self):
        """Get all rock properties"""
        return self.rock_properties
    
    def get_preset_scenarios(self):
        """Get preset scenarios"""
        return self.preset_scenarios