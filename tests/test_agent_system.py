import pytest
import os
from unittest.mock import patch, MagicMock

# Set a dummy API key for tests
os.environ['GEMINI_API_KEY'] = 'test-key'

from src.agents.gemini_agent_system import GeminiAgentSystem

@pytest.fixture
def mock_gemini_model():
    """Fixture to mock the Gemini API call."""
    with patch('google.generativeai.GenerativeModel') as mock_model_class:
        mock_model_instance = MagicMock()
        mock_model_class.return_value = mock_model_instance
        yield mock_model_instance

@pytest.fixture
def agent_system():
    """Fixture to create an instance of the agent system with memory disabled."""
    # Disable memory to isolate the agent logic for this test
    system = GeminiAgentSystem(use_memory=False)
    return system

def test_agent_system_initialization(agent_system):
    """Test that the agent system initializes correctly."""
    assert agent_system is not None
    assert agent_system.use_memory == False

def test_planning_phase_mocked(agent_system, mock_gemini_model):
    """Test the planning phase with a mocked Gemini response."""
    # Mock the response from the Gemini model
    mock_response = MagicMock()
    mock_response.text = '''
    {
      "project_name": "Test Project",
      "overview": "A simple test project.",
      "features": [
        {
          "name": "Core Feature",
          "description": "The main feature.",
          "tasks": [
            {"id": "task001", "title": "First task", "description": "Do something."}
          ]
        }
      ]
    }
    '''
    mock_gemini_model.generate_content.return_value = mock_response

    plan_text = "Build a test project"
    structured_plan = agent_system._planning_phase(plan_text)

    assert structured_plan is not None
    assert structured_plan['project_name'] == "Test Project"
    assert len(structured_plan['features']) == 1
    assert structured_plan['features'][0]['name'] == "Core Feature"

def test_full_process_generates_files(agent_system, mock_gemini_model):
    """Test the full end-to-end process and check for expected files."""
    # Mock responses for all phases
    planner_response = MagicMock()
    planner_response.text = '''
    {
      "project_name": "Auth System",
      "overview": "User authentication.",
      "features": [
        {
          "name": "User Login",
          "description": "Allow users to log in.",
          "tasks": [
            {"id": "auth001", "title": "Create login UI", "description": "Build the login form."}
          ]
        }
      ]
    }
    '''
    critique_response = MagicMock()
    critique_response.text = "APPROVED"
    mock_gemini_model.generate_content.side_effect = [planner_response, critique_response]

    plan_text = "Build an auth system"
    generated_files = agent_system.process_plan(plan_text)

    assert generated_files is not None
    # Check for essential files
    assert '.ai/plans/PLAN.md' in generated_files
    assert '.ai/TASKS.md' in generated_files
    assert '.ai/tasks/auth001_description.md' in generated_files
    assert '.ai/plans/features/user-login-plan.md' in generated_files
