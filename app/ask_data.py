import streamlit as st

from app.qa_engine import answer_question


st.set_page_config(
    page_title="Zippto | Ask the Data",
    page_icon="🌙",
    layout="wide"
)


QUESTIONS = {

    "Business Overview": [
        "How many total orders?",
        "How many night orders?",
        "How many customers?",
        "What is the night order share?"
    ],

    "Unit Economics": [
        "Are night orders profitable?",
        "What is the night margin?",
        "Which city is closest to break-even?",
        "Which city has the highest night demand?",
        "Show city-level profitability"
    ],

    "Experiment Analysis": [
        "Did free delivery work?",
        "Show experiment results",
        "What is the order lift?",
        "What is the incremental margin?",
        "Was the conversion improvement significant?",
        "Was there a novelty effect?"
    ],

    "Customer Behaviour": [
        "Do night users order more during the day?",
        "Show customer behaviour",
        "Do dual-active customers order more?"
    ],

    "Demand Forecast": [
        "What is the night demand forecast?",
        "Show city-level demand forecast",
        "Which forecasting model was selected?"
    ]
}


if "messages" not in st.session_state:

    st.session_state.messages = []


with st.sidebar:

    st.title("Zippto")

    st.caption("Night Owl Analytics")

    st.divider()

    st.subheader("Explore the data")

    category = st.selectbox(
        "Analysis category",
        list(QUESTIONS.keys())
    )

    selected_question = st.selectbox(
        "Business question",
        QUESTIONS[category]
    )

    ask_selected = st.button(
        "Ask question",
        type="primary",
        use_container_width=True
    )

    st.divider()

    if st.button(
        "Clear conversation",
        use_container_width=True
    ):

        st.session_state.messages = []

    st.divider()

    st.subheader("Data sources")

    st.markdown(
        """
        - DuckDB analytical database
        - Validated experiment results
        - Customer behaviour reports
        - Demand forecast exports
        """
    )

    st.caption(
        "Supports predefined business questions. "
        "Answers are generated from validated data "
        "and report exports."
    )


st.title("Zippto | Ask the Data")

st.caption(
    "Explore Night Owl performance, "
    "profitability and experiment findings."
)

st.divider()


if not st.session_state.messages:

    st.info(
        "Select a business question from the sidebar "
        "or enter a supported question below."
    )


for message in st.session_state.messages:

    with st.chat_message(message["role"]):

        st.markdown(message["content"])

        if message.get("source"):

            st.caption(message["source"])


typed_question = st.chat_input(
    "Ask a business question..."
)


prompt = selected_question if ask_selected else typed_question


if prompt:

    st.session_state.messages.append({
        "role": "user",
        "content": prompt
    })

    with st.chat_message("user"):

        st.markdown(prompt)

    with st.chat_message("assistant"):

        try:

            with st.spinner("Retrieving validated results..."):

                result = answer_question(prompt)

            answer = result["answer"]

            source = result.get("source", "")

            st.markdown(answer)

            if source:

                st.caption(source)

        except Exception as error:

            answer = (
                "Unable to retrieve the requested results. "
                "Please check the local database and report files."
            )

            source = ""

            st.error(answer)

            print(error)

    st.session_state.messages.append({
        "role": "assistant",
        "content": answer,
        "source": source
    })
    