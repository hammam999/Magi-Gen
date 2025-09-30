"""
File generator for creating Task-Magic file structure
"""

import os
from pathlib import Path
from datetime import datetime
from typing import Dict, List, Optional

from utils.logger import get_logger

logger = get_logger(__name__)


class FileGenerator:
    """Generate and save Task-Magic file structure"""
    
    def __init__(self, output_dir: Optional[Path] = None):
        """Initialize file generator
        
        Args:
            output_dir: Base directory for output files
        """
        if output_dir is None:
            output_dir = Path("generated") / datetime.now().strftime("%Y%m%d_%H%M%S")
        self.output_dir = Path(output_dir)
        
    def save_files(self, files: Dict[str, str], custom_output_dir: str = None) -> Path:
        """Save generated files to disk
        
        Args:
            files: Dictionary mapping file paths to content
            custom_output_dir: Custom output directory path
            
        Returns:
            Path to the output directory
        """
        # Use custom output directory if provided
        if custom_output_dir:
            output_dir = Path(custom_output_dir) / datetime.now().strftime("%Y%m%d_%H%M%S")
        else:
            output_dir = self.output_dir
            
        # Create output directory
        output_dir.mkdir(parents=True, exist_ok=True)
        
        for file_path, content in files.items():
            # Clean the path and ensure proper extension
            clean_path = file_path.strip('/')
            
            # Add .md extension if missing for Task-Magic files
            if not clean_path.endswith(('.md', '.txt', '.json', '.yaml', '.yml')):
                if any(keyword in clean_path.lower() for keyword in ['plan', 'task', 'feature', 'memory']):
                    clean_path += '.md'
            
            full_path = output_dir / clean_path
            
            # Create parent directories
            full_path.parent.mkdir(parents=True, exist_ok=True)
            
            # Write file
            full_path.write_text(content, encoding='utf-8')
            logger.info(f"Created file: {full_path}")
            
        logger.info(f"All files saved to: {output_dir}")
        return output_dir
        
    def generate_default_structure(self) -> Dict[str, str]:
        """Generate a default Task-Magic structure
        
        Returns:
            Dictionary of file paths and content
        """
        structure = {}
        
        # Create PLAN.md
        structure['.ai/plans/PLAN.md'] = """# Project Plan

## Overview
This is the main project plan document.

## Features
- [Feature 1](features/feature1-plan.md)
- [Feature 2](features/feature2-plan.md)

## Status
Project initialized on {date}
""".format(date=datetime.now().strftime("%Y-%m-%d"))
        
        # Create sample feature plan
        structure['.ai/plans/features/feature1-plan.md'] = """# Feature 1 Plan

## Description
Detailed description of Feature 1.

## Requirements
- Requirement 1
- Requirement 2

## Tasks
- task001: Initial setup
- task002: Implementation
"""
        
        # Create sample task
        structure['.ai/tasks/task001_description.md'] = """---
status: pending
priority: high
dependencies: []
---

# Task 001: Initial Setup

## Description
Set up the basic project structure.

## Test Plan
- Verify all directories are created
- Ensure configuration is valid
"""
        
        # Create TASKS.md
        structure['.ai/TASKS.md'] = """# Task Checklist

## Pending
- [ ] task001: Initial setup (high priority)

## In Progress
_None_

## Completed
_None_

---
*Last updated: {date}*
""".format(date=datetime.now().strftime("%Y-%m-%d %H:%M"))
        
        # Create memory structure
        structure['.ai/memory/TASKS_LOG.md'] = """# Tasks Log

## Archive
_No archived tasks yet_
"""
        
        structure['.ai/memory/PLANS_LOG.md'] = """# Plans Log

## Version History
- v1.0.0 - Initial plan created on {date}
""".format(date=datetime.now().strftime("%Y-%m-%d"))
        
        return structure
        
    def validate_structure(self, files: Dict[str, str]) -> List[str]:
        """Validate the generated file structure
        
        Args:
            files: Dictionary of file paths and content
            
        Returns:
            List of validation errors (empty if valid)
        """
        errors = []
        required_files = [
            '.ai/plans/PLAN.md',
            '.ai/TASKS.md'
        ]
        
        # Check for required files
        for required_file in required_files:
            if required_file not in files:
                errors.append(f"Missing required file: {required_file}")
                
        # Validate task files
        task_files = [f for f in files.keys() if f.startswith('.ai/tasks/') and f.endswith('.md')]
        for task_file in task_files:
            content = files[task_file]
            if 'status:' not in content:
                errors.append(f"Task file {task_file} missing status field")
            if 'priority:' not in content:
                errors.append(f"Task file {task_file} missing priority field")
                
        return errors
