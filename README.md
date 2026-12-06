# Agentic Software Engineering — Proof of Concept

## Project Overview

This project explores agentic software engineering through the development of an Inventory Management System using Python.

The objective is to evaluate how effectively an AI coding agent can interpret requirements, implement software, generate tests and create pull requests under human supervision.

## Project Objectives

- Practise requirements engineering.
- Delegate software implementation to an AI agent.
- Evaluate AI-generated code for correctness and maintainability.
- Review automated unit tests.
- Practise professional Git and GitHub workflows.
- Implement automated testing using GitHub Actions.
- Evaluate the agent's ability to adapt to changing requirements.

## Application Features

Version 1 will support:

- Adding new products.
- Retrieving products by ID.
- Increasing and decreasing stock.
- Removing products.
- Displaying all products.
- Calculating total inventory value.

## Technologies

- Python 3.12
- Python unittest
- Git and GitHub
- OpenAI Codex
- GitHub Actions (planned)

## Development Workflow

1. Human defines requirements and acceptance criteria.
2. AI agent analyses requirements.
3. AI agent implements functionality and unit tests.
4. AI agent creates a branch and submits a pull request.
5. Human reviews implementation and test coverage.
6. AI agent addresses review feedback.
7. Human approves and merges the pull request.

## Documentation

- [Requirements Specification](docs/requirements.md)
- [Agent Prompts](docs/agent-prompts.md)
- [Review Log](docs/review-log.md)
- [Decision Log](docs/decision-log.md)
- [Learning Log](docs/learning-log.md)

## Project Roadmap

- [x] Repository setup
- [x] Project selection
- [x] Requirements engineering
- [ ] Initial AI-generated implementation
- [ ] Automated unit testing
- [ ] Human code review
- [ ] GitHub Actions integration
- [ ] Requirements change and agent evaluation
- [ ] REST API integration
- [ ] Database integration
- [ ] AI-powered inventory assistance

## Current Status

Initial requirements have been defined. Application implementation is awaiting delegation to the AI coding agent.

## Human Oversight

All AI-generated code must be reviewed and verified before being merged. Passing automated tests alone does not guarantee that the implementation satisfies all requirements.