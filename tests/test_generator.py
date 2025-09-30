"""
Tests for file generator module
"""

import pytest
from pathlib import Path
import tempfile
import shutil

from generator.file_generator import FileGenerator


class TestFileGenerator:
    """Test suite for FileGenerator"""
    
    def setup_method(self):
        """Setup test environment"""
        self.temp_dir = tempfile.mkdtemp()
        self.generator = FileGenerator(output_dir=self.temp_dir)
        
    def teardown_method(self):
        """Cleanup test environment"""
        shutil.rmtree(self.temp_dir, ignore_errors=True)
        
    def test_generate_default_structure(self):
        """Test generation of default structure"""
        files = self.generator.generate_default_structure()
        
        # Check required files exist
        assert '.ai/plans/PLAN.md' in files
        assert '.ai/TASKS.md' in files
        assert '.ai/memory/TASKS_LOG.md' in files
        assert '.ai/memory/PLANS_LOG.md' in files
        
        # Check content is not empty
        for path, content in files.items():
            assert content, f"File {path} has empty content"
            
    def test_save_files(self):
        """Test saving files to disk"""
        test_files = {
            '.ai/test.md': '# Test File',
            '.ai/tasks/task001.md': '# Task 001'
        }
        
        output_dir = self.generator.save_files(test_files)
        
        # Check files were created
        for file_path in test_files.keys():
            full_path = output_dir / file_path.strip('/')
            assert full_path.exists(), f"File {full_path} was not created"
            assert full_path.read_text() == test_files[file_path]
            
    def test_validate_structure(self):
        """Test structure validation"""
        # Valid structure
        valid_files = {
            '.ai/plans/PLAN.md': '# Plan',
            '.ai/TASKS.md': '# Tasks',
            '.ai/tasks/task001.md': '---\nstatus: pending\npriority: high\n---\n# Task'
        }
        errors = self.generator.validate_structure(valid_files)
        assert len(errors) == 0
        
        # Invalid structure - missing required file
        invalid_files = {
            '.ai/tasks/task001.md': '# Task'
        }
        errors = self.generator.validate_structure(invalid_files)
        assert len(errors) > 0
        assert any('PLAN.md' in error for error in errors)
