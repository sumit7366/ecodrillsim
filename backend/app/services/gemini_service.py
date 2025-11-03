import os
from typing import Dict, Any, List
import logging
from dotenv import load_dotenv

load_dotenv()

logger = logging.getLogger(__name__)

class GeminiAssistant:
    def __init__(self):
        self.use_mock = True  # Default to mock for now
    
    def get_response(self, message: str, context: Dict[str, Any] = None):
        """Get response from Gemini AI"""
        try:
            return self._get_mock_response(message, context)
        except Exception as e:
            logger.error(f"Gemini service error: {str(e)}")
            return self._get_mock_response(message, context)
    
    def _get_mock_response(self, message: str, context: Dict[str, Any]):
        """Provide mock response"""
        mock_responses = {
            "emission": "For emission reduction, focus on optimizing drilling speed between 40-60 m/h and RPM between 70-90. Use lower mud weight when possible.",
            "efficiency": "To improve efficiency, balance drilling parameters. Consider bit size optimization and real-time parameter adjustment.",
            "shale": "For shale formations, recommended parameters: drilling speed 45 m/h, pressure 120 bar, mud weight 1.4 sg, RPM 85.",
            "sandstone": "For sandstone, use moderate speeds (35-50 m/h) and higher RPM (90-110) due to abrasiveness.",
            "default": "Based on sustainable drilling practices, I recommend monitoring real-time parameters and using adaptive control systems. Key focus areas: energy consumption optimization and emission reduction through parameter tuning."
        }
        
        response_text = mock_responses["default"]
        message_lower = message.lower()
        
        for key in mock_responses:
            if key in message_lower:
                response_text = mock_responses[key]
                break
        
        return {
            "response": f"EcoDrillSim Assistant: {response_text}",
            "suggestions": [
                "Optimize drilling parameters based on real-time feedback",
                "Consider formation-specific best practices",
                "Monitor energy consumption continuously"
            ]
        }