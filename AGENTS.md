# Agent Development Guidelines

## 1. Project Requirements

- Follow the requirements defined in docs/requirements.md.
- Only implement functionality within the assigned task.
- Do not modify requirements without human approval.
- Ask for clarification when requirements are ambiguous or unclear.

## 2. Repository Structure

- Inspect the existing repository structure before implementation.
- Reuse existing implementation and test files wherever appropriate.
- Do not create, rename or delete files or directories without human approval.
- Explain any proposed structural changes before implementing them.

## 3. Code Quality

- Prioritise simplicity, readability and maintainability.
- Write code suitable for a junior Python developer to understand.
- Avoid unnecessary abstractions and premature optimisation.
- Explain unfamiliar or advanced Python features when they are necessary.
- Maintain professional coding standards.
- Never sacrifice correctness, security or data integrity for simplicity.
- Avoid unnecessary external dependencies.

## 4. Planning and Human Approval

Before implementation, provide:

- A short summary of the assigned task.
- Requirements being addressed.
- Files that will be modified.
- Proposed implementation approach.
- Proposed testing approach.
- Any assumptions or uncertainties.

Wait for human approval before implementing the plan.

## 5. Git and GitHub Workflow

- Never commit directly to main.
- Use a task-specific branch based on the latest main.
- Use descriptive commit messages.
- Address review feedback on the existing pull request branch.
- Do not create a replacement pull request unless instructed.
- Never merge your own pull request.
- Wait for human review before merging.

## 6. Testing

- Write unit tests for the assigned requirements.
- Cover normal scenarios, edge cases and invalid inputs.
- Run all relevant tests before submitting changes.
- Do not weaken or remove tests to make an implementation pass.
- Report the test command, number of tests, results and any failures.
- Clearly identify any requirements that have not been verified.

## 7. Pull Request Reporting

Every pull request must include:

- Task summary.
- Requirements implemented.
- Files changed and reasons for changing them.
- Important technical decisions.
- Test results.
- Assumptions and limitations.
- Remaining issues.
- Instructions for the human reviewer.

After each revision, explain what changed since the previous commit.

## 8. Human Oversight

The human retains responsibility for reviewing, approving and merging all changes.

Do not bypass approval requirements or conceal errors, failed tests or unexpected changes.