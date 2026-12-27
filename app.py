
import streamlit as st
import pandas as pd
import os
import json
import io

from groq import Groq
from dotenv import load_dotenv

import content_calendar
import guardrails


# ---------------------------------
# 1. PAGE CONFIGURATION
# ---------------------------------

st.set_page_config(
    page_title="ContentForge",
    page_icon="🚀",
    layout="wide"
)


# ---------------------------------
# 2. GROQ API SETUP
# ---------------------------------

load_dotenv()

api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    st.error("Groq API key not found. Check your .env file.")
    st.stop()

client = Groq(api_key=api_key)


# ---------------------------------
# 3. HELPER FUNCTIONS
# ---------------------------------

def prepare_calendar_data(data):

    updated_calendar = []

    for item in data:

        hashtags = item["hashtags"]

        if isinstance(hashtags, str):
            hashtags = [
                tag.strip()
                for tag in hashtags.split(",")
                if tag.strip()
            ]

        updated_calendar.append({
            "day": str(item["day"]),
            "type": str(item["type"]),
            "topic": str(item["topic"]),
            "text": str(item["text"]),
            "hashtags": hashtags
        })

    return updated_calendar


def calendar_to_dataframe(calendar):

    editable_data = []

    for item in calendar:

        editable_data.append({
            "day": item["day"],
            "type": item["type"],
            "topic": item["topic"],
            "text": item["text"],
            "hashtags": ", ".join(item["hashtags"])
        })

    return pd.DataFrame(editable_data)


# ---------------------------------
# 4. APPLICATION HEADER
# ---------------------------------

st.title("🚀 ContentForge")
st.subheader("AI-Powered Content Calendar Studio")

st.write(
    "Plan, generate and manage your social media "
    "content with the help of AI."
)

st.divider()

st.sidebar.title("ContentForge")
st.sidebar.write("Your AI content assistant")


# ---------------------------------
# 5. GENERATE CONTENT CALENDAR
# ---------------------------------

st.header("📅 Create Your Content Calendar")

topics = st.text_area(
    "Enter your content topics",
    placeholder="Example: Robotics, Artificial Intelligence, ROS2"
)

days = st.number_input(
    "Number of days to plan",
    min_value=1,
    max_value=7,
    value=7
)

if st.button("✨ Generate Calendar"):

    if not topics.strip():

        st.warning("Please enter at least one topic.")

    else:

        is_safe, flagged_words = guardrails.check_input(topics)

        if not is_safe:

            st.error(
                f"Generation blocked! Banned words detected: "
                f"{', '.join(flagged_words)}"
            )

        else:

            topic_list = [
                topic.strip()
                for topic in topics.split(",")
                if topic.strip()
            ]

            day_list = [
                "Monday",
                "Tuesday",
                "Wednesday",
                "Thursday",
                "Friday",
                "Saturday",
                "Sunday"
            ][:int(days)]

            try:

                with st.spinner("AI is creating your calendar..."):

                    calendar = content_calendar.generate_calendar(
                        client,
                        topic_list,
                        day_list
                    )

                st.session_state["calendar"] = calendar

                st.session_state["editor_version"] = (
                    st.session_state.get("editor_version", 0) + 1
                )

                flagged_items = guardrails.check_calendar(calendar)

                if flagged_items:

                    st.warning(
                        "Some generated content was flagged. "
                        "Review it before saving or downloading."
                    )

                else:

                    st.success("Calendar generated successfully!")

            except Exception as e:

                st.error(f"Calendar generation failed: {e}")


# ---------------------------------
# 6. DISPLAY EDITABLE CALENDAR
# ---------------------------------

if "calendar" in st.session_state:

    st.divider()

    st.header("📝 Edit Your Content Calendar")

    editor_version = st.session_state.get("editor_version", 0)

    df = calendar_to_dataframe(
        st.session_state["calendar"]
    )

    edited_df = st.data_editor(
        df,
        use_container_width=True,
        num_rows="fixed",
        key=f"calendar_editor_{editor_version}"
    )


    # ---------------------------------
    # 7. SYNCHRONIZE EDITED DATA
    # ---------------------------------

    # Always collect the latest edits before
    # processing Save or Regenerate buttons.

    current_data = prepare_calendar_data(
        edited_df.to_dict(orient="records")
    )

    st.session_state["calendar"] = current_data


    # ---------------------------------
    # 8. REGENERATE INDIVIDUAL DAYS
    # ---------------------------------

    st.divider()

    st.subheader("🔄 Regenerate Individual Days")

    for index, current_item in enumerate(current_data):

        if st.button(
            f"Regenerate {current_item['day']}",
            key=f"regenerate_{editor_version}_{index}"
        ):

            try:

                with st.spinner(
                    f"Regenerating {current_item['day']}..."
                ):

                    new_item = content_calendar.regenerate_day(
                        client,
                        current_item
                    )

                # Check regenerated content
                test_calendar = current_data.copy()

                test_calendar[index] = new_item

                flagged_items = guardrails.check_calendar(
                    test_calendar
                )

                if flagged_items:

                    st.error(
                        "Regenerated content was flagged. "
                        "The previous content has been kept."
                    )

                    for flagged in flagged_items:

                        st.warning(
                            f"{flagged['day']}: "
                            f"{', '.join(flagged['words'])}"
                        )

                else:

                    # Update only the selected day
                    current_data[index] = new_item

                    st.session_state["calendar"] = current_data

                    # Refresh the editor with updated content
                    st.session_state["editor_version"] = (
                        editor_version + 1
                    )

                    st.success(
                        f"{current_item['day']} regenerated successfully!"
                    )

                    st.rerun()

            except Exception as e:

                st.error(f"Regeneration failed: {e}")


    # ---------------------------------
    # 9. SAFETY CHECK
    # ---------------------------------

    final_data = prepare_calendar_data(
        edited_df.to_dict(orient="records")
    )

    flagged_items = guardrails.check_calendar(final_data)

    if flagged_items:

        st.error(
            "Safety check failed. Remove the flagged words "
            "before saving or downloading."
        )

        for item in flagged_items:

            st.warning(
                f"{item['day']}: {', '.join(item['words'])}"
            )

        safe_to_download = False

    else:

        st.success("Safety check passed!")

        safe_to_download = True


    # ---------------------------------
    # 10. SAVE EDITED CALENDAR
    # ---------------------------------

    st.divider()

    st.subheader("💾 Save Your Calendar")

    if st.button(
        "Save Edited Calendar",
        disabled=not safe_to_download
    ):

        st.session_state["calendar"] = final_data

        content_calendar.save_calendar(final_data)

        st.success("Edited calendar saved successfully!")


    # ---------------------------------
    # 11. DOWNLOAD JSON AND EXCEL
    # ---------------------------------

    st.divider()

    st.subheader("⬇️ Download Your Calendar")

    col1, col2 = st.columns(2)

    # JSON download

    json_data = json.dumps(
        final_data,
        indent=4,
        ensure_ascii=False
    )

    with col1:

        st.download_button(
            label="📄 Download JSON",
            data=json_data,
            file_name="contentforge_calendar.json",
            mime="application/json",
            disabled=not safe_to_download,
            use_container_width=True
        )


    # Excel download

    excel_df = pd.DataFrame(final_data)

    excel_df["hashtags"] = excel_df["hashtags"].apply(
        lambda tags: ", ".join(tags)
    )

    excel_buffer = io.BytesIO()

    with pd.ExcelWriter(
        excel_buffer,
        engine="openpyxl"
    ) as writer:

        excel_df.to_excel(
            writer,
            index=False,
            sheet_name="Content Calendar"
        )

        worksheet = writer.sheets["Content Calendar"]

        # Adjust column widths
        for column_cells in worksheet.columns:

            max_length = max(
                len(str(cell.value or ""))
                for cell in column_cells
            )

            worksheet.column_dimensions[
                column_cells[0].column_letter
            ].width = min(max_length + 3, 60)


    with col2:

        st.download_button(
            label="📊 Download Excel",
            data=excel_buffer.getvalue(),
            file_name="contentforge_calendar.xlsx",
            mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
            disabled=not safe_to_download,
            use_container_width=True
        )
