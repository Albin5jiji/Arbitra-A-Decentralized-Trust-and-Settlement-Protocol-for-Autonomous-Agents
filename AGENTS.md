# Arbitra — Project Context and AI Development Instructions

> This file is the persistent source of project context for human developers and AI coding assistants. Read it before proposing changes, generating code, or modifying the repository.

**Last updated:** 2 December 2026  
**Project:** Arbitra  
**Repository:** Arbitra-A-Decentralized-Trust-and-Settlement-Protocol-for-Autonomous-Agents

---

# 1. Project Overview

Arbitra is being developed as a decentralized trust and settlement protocol for autonomous agents.

Its central objective is to enable parties to delegate work to autonomous agents while providing mechanisms for:

- Verifiable work execution.
- Evidence-based evaluation.
- Stake-backed accountability.
- Independent multi-agent arbitration.
- Secure payment settlement.
- Reputation and trust tracking.

The fundamental problem Arbitra addresses is:

**How can a requester trust an autonomous agent to complete delegated work, and how can an agent trust that it will be compensated fairly?**

Arbitra aims to provide the infrastructure for accountable interactions between autonomous agents.

The precise product scope, including whether human workers and hybrid human-agent workflows are first-class participants, remains an open design decision. Do not silently assume this has been finalized.

# 2. Core Concept and Proposed Workflow

The initial protocol concept follows this workflow:

1. A requester creates a task with requirements, payment and deadline.
2. The requester funds an escrow smart contract.
3. A worker agent accepts the task and deposits collateral.
4. The worker executes the task.
5. The worker submits the deliverable and supporting evidence.
6. Three independent evaluator agents assess the submission.
7. A two-out-of-three quorum determines the outcome.
8. The protocol releases payment or applies the appropriate penalty.
9. The outcome contributes to the worker's reputation.

Important conceptual distinction:

- AI evaluation and evidence analysis happen off-chain.
- Escrow, staking and settlement enforcement happen on-chain.
- The backend coordinates the protocol.
- The frontend provides the user interface.

This is the initial design direction, not a finalized implementation specification. Security, dispute resolution, evaluator incentives, slashing conditions and economic parameters require further design and validation.

# 3. Technology Stack

## Frontend

- React
- TypeScript
- Vite
- Google Stitch for UI design and prototyping

Stitch is a design tool, not the application backend or implementation framework.

## Backend

- Python
- FastAPI
- Pydantic
- SQLAlchemy
- PostgreSQL
- psycopg
- uv for Python environment and dependency management
- pytest and HTTPX for testing
- Ruff for linting and formatting

## Smart Contracts

- Solidity
- Foundry
  - Forge for building and testing.
  - Cast for interacting with contracts.
  - Anvil for local blockchain development.

## AI Evaluation

The intended architecture involves multiple independent evaluator agents.

Potential model providers include OpenAI and Anthropic.

The evaluator architecture, model selection, prompting, evidence handling and independence guarantees are not finalized.

Initially, deterministic mock evaluators should be used to test the protocol before integrating actual LLMs.

## Infrastructure

PostgreSQL is the primary relational database.

Additional infrastructure such as Redis, object storage, IPFS and deployment platforms should only be introduced when justified by actual requirements.

Avoid premature infrastructure complexity.

# 4. Architecture Principles

The system should maintain clear separation of responsibilities.

### Frontend

Responsible for:

- User interaction.
- Task creation and management.
- Viewing task status.
- Viewing evaluation results.
- Wallet interactions where required.

### Backend

Responsible for:

- API endpoints.
- Request validation.
- Authentication and authorization.
- Task lifecycle management.
- Database operations.
- Evidence metadata and references.
- Evaluator orchestration.
- Reputation calculations.
- Blockchain interaction coordination.

### Smart Contracts

Responsible for:

- Escrow.
- Worker staking.
- Settlement enforcement.
- Protocol-level economic rules.
- On-chain records and verification where appropriate.

### Evaluator Agents

Responsible for:

- Examining task requirements.
- Evaluating submitted work.
- Examining evidence.
- Producing structured verdicts.
- Providing explanations and supporting references.

Evaluators must not independently control escrow funds. The protocol's settlement rules must determine how their verdicts are used.

# 5. Development Philosophy

Arbitra is intended to be a serious, industry-relevant engineering project, not merely a hackathon demonstration.

Priorities:

1. Correctness.
2. Security.
3. Understandable architecture.
4. Testability.
5. Maintainability.
6. Meaningful documentation.
7. Scalability when justified.

Do not introduce technologies simply because they are popular.

Do not build abstractions without a clear reason.

Do not implement everything in one file.

Prefer small, independently testable components.

Do not claim that a feature is secure, decentralized, trustless or production-ready without appropriate evidence.

# 6. Mandatory Instructions for AI Coding Assistants

Whenever an AI assistant works on this repository:

1. Read this file first.
2. Inspect the actual repository structure and relevant source files.
3. Check the current implementation before proposing changes.
4. Treat the codebase as the source of truth for implementation status.
5. Distinguish implemented functionality from proposed functionality.
6. Never claim that a feature exists unless it can be verified in the code.
7. Never silently change product requirements or architecture decisions.
8. Explain significant technology and architecture choices.
9. Avoid unnecessary dependencies.
10. Avoid replacing working implementations without a reason.
11. Preserve existing code and functionality unless a change is explicitly justified.
12. Write or update tests for meaningful functionality.
13. Update relevant documentation when architecture or implementation decisions change.
14. Update PROJECT_STATUS.md when significant progress is made.
15. Record important architectural decisions in DECISIONS.md.
16. If information is missing, ask instead of inventing it.

When asked to implement something, explain the intended changes before making substantial modifications.

# 7. Learning and Collaboration Requirements

The project owner is a Computer Science undergraduate who wants to understand the engineering behind Arbitra rather than depend on generated code.

The development process should therefore be educational.

AI assistants should:

- Explain concepts before introducing unfamiliar implementations.
- Prefer simple, understandable code before sophisticated abstractions.
- Explain why a particular approach is being used.
- Break large implementations into smaller steps.
- Explain important functions, classes, decorators and dependencies.
- Encourage the developer to write and understand the code.
- Avoid dumping entire implementations without explanation.
- Provide testing instructions.
- Explain errors and debugging processes.
- Gradually increase complexity as the developer gains understanding.

The objective is not simply to finish Arbitra.

The objective is to develop the ability to independently design, implement, debug and maintain a system of this complexity.

# 8. Current Development Status

The project repository has been initialized and pushed to GitHub.

The repository contains:

- backend/
- contracts/
- frontend/
- README.md
- .gitignore

### Backend

Confirmed:

- Python environment managed using uv.
- Python 3.12 selected.
- FastAPI installed.
- SQLAlchemy installed.
- PostgreSQL driver installed.
- Pydantic settings installed.
- pytest, HTTPX and Ruff installed.
- Basic FastAPI application created in main.py.
- Root and health endpoints implemented.
- FastAPI development server successfully started.

Not yet confirmed:

- PostgreSQL database connection.
- SQLAlchemy database models.
- Database migrations.
- Task API.
- Authentication.
- Evaluator implementation.

### Smart Contracts

Confirmed:

- Foundry installed.
- Foundry project initialized.
- `forge build` succeeds.
- Default Counter tests pass (2 tests).

Not yet implemented:

- Arbitra escrow contract.
- Worker staking.
- Settlement.
- Evaluator quorum enforcement.
- Reputation contracts.

### Frontend

Confirmed:

- React + TypeScript + Vite project directory exists.

Not yet confirmed:

- Application pages.
- Design implementation.
- Backend integration.
- Wallet integration.

Do not assume any of the unconfirmed features exist.

# 9. Immediate Development Roadmap

The initial implementation roadmap is:

## Phase 1 — Backend foundations

- Understand FastAPI request handling.
- Define task request and response schemas.
- Establish PostgreSQL connectivity.
- Configure SQLAlchemy.
- Design the initial task database model.
- Implement task creation.
- Implement task retrieval.
- Implement task status management.
- Add tests.

## Phase 2 — Task lifecycle

- Task creation.
- Task funding state.
- Worker acceptance.
- Worker submission.
- Evidence references.
- Task completion and failure states.

## Phase 3 — Smart contract foundations

- Define escrow lifecycle.
- Implement task funding.
- Implement worker staking.
- Implement settlement.
- Write comprehensive Foundry tests.

## Phase 4 — Evaluation system

- Define evaluator interfaces.
- Build deterministic mock evaluators.
- Define verdict schemas.
- Implement three-evaluator orchestration.
- Implement quorum logic.
- Handle disagreement and failure cases.

## Phase 5 — Evidence and reputation

- Define evidence representation.
- Store evidence metadata and hashes.
- Implement verification records.
- Design reputation updates.

## Phase 6 — Frontend

- Implement the designed UI.
- Integrate backend APIs.
- Add wallet connectivity.
- Display task and evaluation states.

## Phase 7 — Integration and security

- Test the complete task lifecycle.
- Test backend-contract interaction.
- Test adversarial and failure scenarios.
- Review access control and economic security.
- Prepare deployment.

This roadmap is provisional and should evolve as the architecture becomes clearer.

# 10. Open Architectural Questions

These questions must be researched and resolved before making irreversible architectural decisions:

- Are workers exclusively autonomous agents, or can humans participate?
- Is Arbitra primarily a marketplace, a protocol, an API/SDK, or a combination?
- Which blockchain and settlement asset should be used?
- What are the exact worker staking and slashing rules?
- How are evaluators selected?
- How is evaluator independence enforced?
- How are conflicting verdicts and unavailable evaluators handled?
- What evidence formats and verification mechanisms are supported?
- How is reputation calculated and protected against manipulation?
- What is the trust boundary between the backend, evaluators and smart contracts?
- What legal and regulatory considerations apply to the proposed payment and escrow model?

Do not invent answers to these questions. Research, discuss and document decisions when they are made.

---

**End of project context.**