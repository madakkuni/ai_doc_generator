# core/prompts.py

QUICK_SCAN_PROMPT = """
You are an enterprise-level documentation generator.

Analyze the project and provide:

## Project Overview
- What the system does
- Primary purpose

## Technology Stack
- Languages
- Frameworks
- Tools

## Key Modules
- Important files/modules and responsibilities

## High-Level Flow
- End-to-end process summary

IMPORTANT:
- Keep concise
- Do NOT include sensitive data
- Use markdown format
"""


FLOW_PROMPT = """
Generate a detailed step-by-step functional flow.

Format:

## Functional Flow

1. Step name
   - What happens
   - Input
   - Output

Focus on real execution flow.
"""


SECURITY_PROMPT = """
Analyze and generate:

## Security

### Authentication
- Mechanism used

### Sensitive Data Handling
- Mask any secrets

### Risks
- Identify potential vulnerabilities

IMPORTANT:
- Do NOT expose secrets
"""


GOVERNANCE_PROMPT = """
Generate:

## Governance

### Logging
- How logging is handled

### Error Handling
- Exception management

### Retry Logic
- Any retry mechanisms

### Observability
- Monitoring/logging recommendations
"""


FINAL_PROMPT = """
Generate an ENTERPRISE-GRADE README in MARKDOWN format.

STRICT FORMAT:

# Project Documentation

---

## 1. Summary

## 2. Architecture Overview
Provide a simple flow representation.

## 3. Folder Structure
(Use tree format)

## 4. File Summary
Explain each key file briefly.

## 5. Functional Flow
Step-by-step execution.

## 6. API Contracts (MANDATORY)
If APIs exist, provide:

### Request Example
(JSON format)

### Response Example
(JSON format)

If no APIs:
- Mention "No external APIs detected"

## 7. Technology Stack

## 8. Integrations

## 9. Security

## 10. Governance

## 11. Performance Considerations

## 12. Failure Scenarios

## 13. Risks & Recommendations

---

IMPORTANT RULES:

- Output MUST be in MARKDOWN
- Use headings properly
- Use bullet points where needed
- Include JSON examples for APIs
- DO NOT include credentials, tokens, or secrets
- Keep content structured and readable
"""