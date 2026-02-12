"""Shared test fixtures for Todo CLI tests."""

import pytest

from src.services.task_service import TaskService
from src.storage.memory import MemoryStorage


@pytest.fixture
def storage():
    """Provide a fresh MemoryStorage instance for each test."""
    return MemoryStorage()


@pytest.fixture
def service(storage):
    """Provide a TaskService instance with fresh storage for each test."""
    return TaskService(storage)
