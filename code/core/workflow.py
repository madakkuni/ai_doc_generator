from concurrent.futures import ThreadPoolExecutor
from core.prompts import *


def quick_scan(files):
    combined_data = "\n".join([f["content"] for f in files[:10]])
    return QUICK_SCAN_PROMPT + "\n" + combined_data


def flow_agent(files):
    combined_data = "\n".join([f["content"] for f in files[:15]])
    return FLOW_PROMPT + "\n" + combined_data


def security_agent(files):
    combined_data = "\n".join([f["content"] for f in files[:15]])
    return SECURITY_PROMPT + "\n" + combined_data


def governance_agent(files):
    combined_data = "\n".join([f["content"] for f in files[:15]])
    return GOVERNANCE_PROMPT + "\n" + combined_data


def run_hybrid_pipeline(files, logger, tree, file_summary):
    logger.info("Starting Hybrid Pipeline")

    # ---------------- STEP 1 ----------------
    logger.info("Preparing quick scan")
    quick_prompt = quick_scan(files)

    # ---------------- STEP 2 ----------------
    logger.info("Running parallel agents")

    with ThreadPoolExecutor(max_workers=3) as executor:
        futures = {
            "flow": executor.submit(flow_agent, files),
            "security": executor.submit(security_agent, files),
            "governance": executor.submit(governance_agent, files),
        }

        agent_prompts = {k: f.result() for k, f in futures.items()}

    # ---------------- STEP 3 ----------------
    logger.info("Building final prompt")

    final_prompt = f"""
{FINAL_PROMPT}

---

## Folder Structure
{tree}

## File Summary
{file_summary}

---

## AI Analysis Input

### Quick Scan
{quick_prompt}

### Flow
{agent_prompts['flow']}

### Security
{agent_prompts['security']}

### Governance
{agent_prompts['governance']}
"""

    logger.info("Final prompt prepared")

    return final_prompt