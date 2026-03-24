import os
import time
import random
from openai import AzureOpenAI
from dotenv import load_dotenv

load_dotenv()

client = AzureOpenAI(
    api_key=os.getenv("AZURE_OPENAI_API_KEY"),
    api_version=os.getenv("AZURE_OPENAI_API_VERSION"),
    azure_endpoint=os.getenv("AZURE_OPENAI_ENDPOINT")
)

# ---------------- GLOBAL TRACKING ----------------
api_call_count = 0
api_call_details = []


def stream_llm(prompt, logger, purpose="documentation_generation", retries=3):
    """
    Enterprise-grade streaming LLM function with:
    - API tracking
    - retry with jitter
    - token estimation
    """

    global api_call_count, api_call_details

    # ---- Track API call ----
    api_call_count += 1
    call_id = api_call_count

    logger.info(f"[LLM CALL {call_id}] Purpose: {purpose}")

    # ---- Token estimation (lightweight) ----
    input_tokens = len(prompt) // 4

    for attempt in range(retries):
        try:
            stream = client.chat.completions.create(
                model=os.getenv("AZURE_OPENAI_DEPLOYMENT_NAME"),
                messages=[
                    {
                        "role": "system",
                        "content": "You are an enterprise-level documentation generator."
                    },
                    {
                        "role": "user",
                        "content": prompt[:20000]  # limit input size
                    }
                ],
                temperature=0.2,
                stream=True,
                timeout=60
            )

            full_output = ""

            for chunk in stream:
                if chunk.choices and chunk.choices[0].delta.content:
                    content = chunk.choices[0].delta.content
                    full_output += content
                    yield content

            # ---- Token estimation ----
            output_tokens = len(full_output) // 4

            api_call_details.append({
                "call_id": call_id,
                "purpose": purpose,
                "input_tokens": input_tokens,
                "output_tokens": output_tokens,
                "total_tokens": input_tokens + output_tokens
            })

            logger.info(
                f"[LLM CALL {call_id}] Tokens → Input: {input_tokens}, Output: {output_tokens}"
            )

            return

        except Exception as e:
            if "429" in str(e):
                wait = min((2 ** attempt) + random.uniform(0.5, 2), 10)
                logger.warning(f"[LLM CALL {call_id}] 429 Retry in {wait:.2f}s")
                time.sleep(wait)

            elif "timeout" in str(e).lower():
                logger.warning(f"[LLM CALL {call_id}] Timeout retry")
                time.sleep(2)

            else:
                logger.error(f"[LLM CALL {call_id}] Error: {str(e)}")
                yield f"\n[ERROR]: {str(e)}"
                return