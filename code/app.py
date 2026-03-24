import streamlit as st
from dotenv import load_dotenv
import os
import time

load_dotenv()

from core.processor import read_files, build_tree, summarize_files
from core.sanitizer import sanitize_text
from core.workflow import run_hybrid_pipeline
from core.doc_generator import create_doc
from utils.helpers import extract_zip
from utils.logger import setup_logger
from utils.azure_client import stream_llm, api_call_count, api_call_details

# Setup
logger = setup_logger()

st.set_page_config(layout="wide")
st.title("🧠 AI Project Documentation Generator")

# --- INPUT ---
st.header("📂 Project Input")

project_name = st.text_input("Project Name")
uploaded_file = st.file_uploader("Upload ZIP", type=["zip"])
entry_file = st.text_input("Entry File (optional)")

# --- OUTPUT CONFIG ---
st.header("📄 Output Configuration")

sections = st.multiselect(
    "Select sections",
    ["Executive Summary", "Functional Flow", "Security", "Governance"],
    default=["Executive Summary", "Functional Flow"]
)

# --- FORMAT ---
st.header("📥 Output Format")
st.info("Output will be generated as README.md")

# --- GENERATE ---
if st.button("🚀 Generate Documentation"):
    try:
        if not uploaded_file:
            st.warning("⚠️ Please upload a ZIP file")
            st.stop()

        if not project_name:
            st.warning("⚠️ Please enter project name")
            st.stop()

        # UI Elements
        progress_bar = st.progress(0)
        status = st.empty()
        log_box = st.empty()
        file_progress = st.empty()
        output_box = st.empty()

        logs = []

        def update_log(msg):
            logs.append(msg)
            log_box.text("\n".join(logs[-20:]))
            logger.info(msg)

        start_time = time.time()

        # ---------------- STEP 1 ----------------
        status.text("📦 Extracting ZIP...")
        progress_bar.progress(5)
        update_log("Starting ZIP extraction")

        path = extract_zip(uploaded_file)
        update_log(f"ZIP extracted to: {path}")

        # ---------------- STEP 2 ----------------
        status.text("📂 Reading project files...")
        progress_bar.progress(15)

        files = read_files(path)
        total_files = len(files)

        if total_files == 0:
            st.error("❌ No valid files found in project")
            st.stop()

        st.info(f"📊 Files detected: {total_files}")
        update_log(f"Total files: {total_files}")

        # ---------------- STEP 3 ----------------
        status.text("🌲 Building folder structure...")
        progress_bar.progress(25)

        tree = build_tree(path)
        file_summary = summarize_files(files)

        update_log("Folder tree + file summary generated")

        # ---------------- STEP 4 ----------------
        status.text("🔐 Sanitizing files...")
        progress_bar.progress(40)

        for i, f in enumerate(files):
            f["content"] = sanitize_text(f["content"])

            percent = int((i + 1) / total_files * 100)
            file_progress.text(f"Sanitizing {i+1}/{total_files} ({percent}%)")

            if i % 5 == 0:
                update_log(f"Sanitized {i+1} files")

        update_log("Sanitization complete")

        # ---------------- STEP 5 ----------------
        status.text("🧠 Preparing AI prompt...")
        progress_bar.progress(60)

        final_prompt = run_hybrid_pipeline(files, logger, tree, file_summary)
        update_log("Hybrid pipeline completed")

        # ---------------- STEP 6 ----------------
        status.text("📡 Streaming AI output...")
        progress_bar.progress(75)

        final_doc = ""

        for chunk in stream_llm(final_prompt, logger, purpose="documentation_generation"):
            if isinstance(chunk, str):
                final_doc += chunk
                output_box.text(final_doc[-5000:])
                time.sleep(0.01)

        update_log("Streaming completed")

        # ---------------- STEP 7 ----------------
        status.text("📄 Generating README.md...")
        progress_bar.progress(90)

        file_path = create_doc(final_doc, project_name)
        update_log(f"Document saved: {file_path}")

        # ---------------- DONE ----------------
        end_time = time.time()
        total_time = round(end_time - start_time, 2)

        progress_bar.progress(100)
        status.text("✅ Completed Successfully")

        st.success("🎉 Documentation Generated Successfully!")

        # ---------------- SUMMARY ----------------
        st.subheader("📊 Execution Summary")

        st.write(f"⏱️ Total Time: {total_time} seconds")
        st.write(f"📂 Files Processed: {total_files}")
        st.write(f"📄 Output File: {os.path.abspath(file_path)}")

        # Token estimation
        input_tokens = len(final_prompt) // 4
        output_tokens = len(final_doc) // 4

        st.write(f"🧠 Input Tokens (est): {input_tokens}")
        st.write(f"🧠 Output Tokens (est): {output_tokens}")
        st.write(f"🧠 Total Tokens: {input_tokens + output_tokens}")

        # ---------------- LLM USAGE ----------------
        st.subheader("🧠 LLM Usage")

        st.write(f"Total API Calls: {api_call_count}")

        for call in api_call_details:
            st.write({
                "Call ID": call["call_id"],
                "Purpose": call["purpose"],
                "Input Tokens": call["input_tokens"],
                "Output Tokens": call["output_tokens"],
                "Total Tokens": call["total_tokens"]
            })

        st.info("Purpose: Enterprise Documentation Generation")

        # ---------------- PREVIEW ----------------
        st.subheader("📊 Output Preview")
        st.text(final_doc)

        # ---------------- DOWNLOAD ----------------
        with open(file_path, "rb") as f:
            file_bytes = f.read()

        st.download_button(
            "📥 Download README.md",
            file_bytes,
            file_name=file_path
        )

    except Exception as e:
        logger.error(str(e))
        st.error("❌ Something went wrong")