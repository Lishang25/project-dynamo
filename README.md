# Project Dynamo - Log Report Task

This repository contains the repaired and corrected Terminal-Bench 2 (Harbor) task for parsing Apache-style logs into a structured JSON report. 

## Task Summary
Given an Apache-style access log located at `/app/access.log`, the task is to generate a JSON report containing the total requests, count of unique IP addresses, and the most frequently accessed path.

## Repaired Axes
1. **Format:** Corrected `task.toml` configuration to specify artifacts as a TOML array.
2. **Environment:** Pinned the base Docker image by its `@sha256` digest (`python:3.11-slim-bookworm`) and removed the solution hint leak from the build context.
3. **Verifier:** Implemented robust pytest assertions matching success criteria 1:1, directed rewards/CTRF outputs to `/logs/verifier/`, and generated standard `ctrf.json` reports.
4. **Instruction:** Rewrote the prompt in `instruction.md` with numbered success criteria and explicit output constraints.

## Verification & Testing
To run verification with the Harbor CLI harness:

### 1. Reference Solution (Oracle)
Verify that the oracle agent successfully solves the task and scores a reward of `1.0`:
```bash
harbor run -p . -a oracle -o ~/P1/jobs
```

### 2. No-Op Agent
Verify that the no-op agent fails the strict verification checks and scores a reward of `0.0`:
```bash
harbor run -p . --agent nop -o ~/P1/jobs
```
