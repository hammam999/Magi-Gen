"""
Tests for agent system
"""

import pytest
import os
from unittest.mock import Mock, patch

from agents.gemini_agent_system import GeminiAgentSystem


class TestGeminiAgentSystem:
    """Test suite for GeminiAgentSystem"""
    
    @pytest.fixture
    def mock_api_key(self):
        """Mock API key for testing"""
        with patch.dict(os.environ, {'GEMINI_API_KEY': 'test_key'}):
            yield
            
    def test_init_without_api_key(self):
        """Test initialization without API key raises error"""
        with patch.dict(os.environ, {}, clear=True):
            with pytest.raises(ValueError, match="GEMINI_API_KEY"):
                GeminiAgentSystem()
                
    @patch('google.generativeai.configure')
    @patch('google.generativeai.GenerativeModel')
    def test_init_with_api_key(self, mock_model, mock_configure, mock_api_key):
        """Test successful initialization with API key"""
        system = GeminiAgentSystem(use_memory=False)
        assert system.api_key == 'test_key'
        mock_configure.assert_called_once_with(api_key='test_key')
        
    @patch('google.generativeai.configure')
    @patch('google.generativeai.GenerativeModel')
    def test_progress_callback(self, mock_model, mock_configure, mock_api_key):
        """Test progress callback functionality"""
        callback = Mock()
        system = GeminiAgentSystem(progress_callback=callback, use_memory=False)
        
        test_message = "Test progress"
        system._emit_progress(test_message)
        callback.assert_called_once_with(test_message)
