"""
Gemini-powered Prompt Optimizer
Uses Google Gemini API to enhance and optimize prompts
"""

import os
from typing import Dict, Any, Optional
import google.generativeai as genai
from dotenv import load_dotenv
import json
import time

# Load environment variables
load_dotenv()


class GeminiPromptOptimizer:
    """Optimizes prompts using Google Gemini AI"""
    
    def __init__(self):
        """Initialize Gemini API"""
        api_key = os.getenv('GEMINI_API_KEY')
        if not api_key:
            raise ValueError("GEMINI_API_KEY not found in environment variables")
        
        genai.configure(api_key=api_key)
        
        # Use Gemini Flash 2.0 for fast responses
        self.model = genai.GenerativeModel('gemini-2.0-flash-exp')
        
        # Generation config for optimal results
        self.generation_config = genai.GenerationConfig(
            temperature=0.7,
            top_p=0.95,
            top_k=40,
            max_output_tokens=8192,
        )
    
    def optimize_prompt(self, base_prompt: str, optimization_goal: str = "clarity") -> Dict[str, Any]:
        """
        Optimize a prompt using Gemini AI
        
        Args:
            base_prompt: The original prompt to optimize
            optimization_goal: Goal for optimization (clarity, specificity, effectiveness)
            
        Returns:
            Dict with optimized prompt and analysis
        """
        
        optimization_prompt = f"""
You are an expert Prompt Engineer specializing in optimizing prompts for AI models.

## Task
Optimize the following prompt to make it more effective, following the PCTF framework (Persona, Context, Task, Format).

## Original Prompt
{base_prompt}

## Optimization Goal
{optimization_goal}

## Requirements
1. Enhance clarity and specificity
2. Add missing context if needed
3. Improve task definition
4. Ensure format instructions are clear
5. Add examples if helpful
6. Remove ambiguity
7. Make it more actionable

## Output Format
Provide your response in JSON format:
{{
    "optimized_prompt": "The enhanced prompt text",
    "improvements_made": ["List of specific improvements"],
    "effectiveness_score": 0-100,
    "suggestions": ["Additional suggestions for the user"]
}}
"""
        
        try:
            # Generate optimized prompt
            response = self.model.generate_content(
                optimization_prompt,
                generation_config=self.generation_config
            )
            
            # Extract JSON from response
            response_text = response.text
            
            # Try to parse JSON
            try:
                # Find JSON block in response
                import re
                json_match = re.search(r'\{.*\}', response_text, re.DOTALL)
                if json_match:
                    result = json.loads(json_match.group())
                else:
                    # Fallback if no JSON found
                    result = {
                        "optimized_prompt": response_text,
                        "improvements_made": ["Gemini optimization applied"],
                        "effectiveness_score": 85,
                        "suggestions": []
                    }
            except json.JSONDecodeError:
                # If JSON parsing fails, return the raw response
                result = {
                    "optimized_prompt": response_text,
                    "improvements_made": ["Gemini optimization applied"],
                    "effectiveness_score": 80,
                    "suggestions": []
                }
            
            return result
            
        except Exception as e:
            print(f"Error optimizing prompt: {e}")
            return {
                "optimized_prompt": base_prompt,
                "improvements_made": [],
                "effectiveness_score": 0,
                "suggestions": [f"Error: {str(e)}"]
            }
    
    def enhance_with_examples(self, prompt: str, domain: str) -> str:
        """
        Enhance prompt with relevant examples based on domain
        
        Args:
            prompt: The prompt to enhance
            domain: The domain/context (e.g., "web_development", "data_science")
            
        Returns:
            Enhanced prompt with examples
        """
        
        example_prompt = f"""
Add relevant, high-quality examples to this prompt based on the domain "{domain}".

Original Prompt:
{prompt}

Requirements:
1. Add 2-3 concrete examples that illustrate the expected output
2. Examples should be from the {domain} domain
3. Keep examples concise but clear
4. Format examples properly

Return the enhanced prompt with examples integrated naturally.
"""
        
        try:
            response = self.model.generate_content(
                example_prompt,
                generation_config=self.generation_config
            )
            return response.text
        except Exception as e:
            print(f"Error adding examples: {e}")
            return prompt
    
    def validate_prompt_structure(self, prompt: str) -> Dict[str, Any]:
        """
        Validate if prompt follows PCTF structure
        
        Args:
            prompt: The prompt to validate
            
        Returns:
            Validation results with scores and suggestions
        """
        
        validation_prompt = f"""
Analyze this prompt and check if it follows the PCTF framework (Persona, Context, Task, Format).

Prompt to analyze:
{prompt}

Provide a detailed analysis in JSON format:
{{
    "has_persona": true/false,
    "persona_score": 0-100,
    "has_context": true/false,
    "context_score": 0-100,
    "has_task": true/false,
    "task_score": 0-100,
    "has_format": true/false,
    "format_score": 0-100,
    "overall_score": 0-100,
    "missing_elements": ["List of missing PCTF elements"],
    "recommendations": ["Specific recommendations for improvement"]
}}
"""
        
        try:
            response = self.model.generate_content(
                validation_prompt,
                generation_config=self.generation_config
            )
            
            # Parse JSON response
            response_text = response.text
            import re
            json_match = re.search(r'\{.*\}', response_text, re.DOTALL)
            if json_match:
                return json.loads(json_match.group())
            else:
                return {
                    "has_persona": False,
                    "persona_score": 0,
                    "has_context": False,
                    "context_score": 0,
                    "has_task": False,
                    "task_score": 0,
                    "has_format": False,
                    "format_score": 0,
                    "overall_score": 0,
                    "missing_elements": ["Unable to parse validation"],
                    "recommendations": ["Please check prompt structure"]
                }
                
        except Exception as e:
            print(f"Error validating prompt: {e}")
            return {
                "error": str(e),
                "overall_score": 0
            }
    
    def generate_alternative_prompts(self, base_prompt: str, num_alternatives: int = 3) -> list:
        """
        Generate alternative versions of a prompt
        
        Args:
            base_prompt: The original prompt
            num_alternatives: Number of alternatives to generate
            
        Returns:
            List of alternative prompts
        """
        
        alternatives_prompt = f"""
Generate {num_alternatives} alternative versions of this prompt, each with a different approach or emphasis.

Original Prompt:
{base_prompt}

Requirements:
1. Each alternative should maintain the core objective
2. Vary the persona, tone, or approach
3. Some can be more detailed, others more concise
4. All should follow PCTF framework

Format your response as a numbered list:
1. [First alternative]
2. [Second alternative]
3. [Third alternative]
"""
        
        try:
            response = self.model.generate_content(
                alternatives_prompt,
                generation_config=self.generation_config
            )
            
            # Parse alternatives from response
            alternatives = []
            lines = response.text.split('\n')
            for line in lines:
                if line.strip() and line[0].isdigit():
                    # Remove numbering and clean up
                    alt = re.sub(r'^\d+\.\s*', '', line)
                    if alt:
                        alternatives.append(alt)
            
            return alternatives[:num_alternatives] if alternatives else [base_prompt]
            
        except Exception as e:
            print(f"Error generating alternatives: {e}")
            return [base_prompt]
    
    def create_chain_of_thought_prompt(self, task: str, context: str) -> str:
        """
        Create a chain-of-thought prompt for complex reasoning
        
        Args:
            task: The main task to accomplish
            context: Context and requirements
            
        Returns:
            Chain-of-thought enhanced prompt
        """
        
        cot_prompt = f"""
Transform this task into a chain-of-thought prompt that guides step-by-step reasoning.

Task: {task}
Context: {context}

Create a prompt that:
1. Breaks down the problem into logical steps
2. Encourages showing work and reasoning
3. Includes verification steps
4. Asks for explanations at each stage

Return the complete chain-of-thought prompt.
"""
        
        try:
            response = self.model.generate_content(
                cot_prompt,
                generation_config=self.generation_config
            )
            return response.text
        except Exception as e:
            print(f"Error creating chain-of-thought prompt: {e}")
            return f"{task}\n\nPlease think step-by-step and explain your reasoning."
