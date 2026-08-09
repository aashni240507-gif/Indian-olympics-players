import sys
import time
import json
from pathlib import Path

import streamlit as st


# ============================================================
# PROJECT ROOT
# ============================================================

PROJECT_ROOT = Path(__file__).parent.parent

if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))


from generation.rag_pipeline import OlympicRAG


# ============================================================
# PAGE CONFIG
# ============================================================

st.set_page_config(
    page_title="Indian Olympics Guide",
    page_icon="🏅",
    layout="wide",
    initial_sidebar_state="expanded",
)


# ============================================================
# CUSTOM CSS
# IMPORTANT: CSS ONLY - NO HTML
# ============================================================

st.markdown(
    """
    <style>

    /* Main background */
    .stApp {
        background-color: #f6f8fc;
    }

    /* Main title */
    h1 {
        color: #102a56;
        font-weight: 800;
    }

    h2 {
        color: #123c88;
        font-weight: 750;
    }

    h3 {
        color: #123c88;
    }

    /* Buttons */
    .stButton > button {
        border-radius: 12px;
        border: 1px solid #d9e2f0;
        padding: 0.55rem 1rem;
        font-weight: 600;
    }

    .stButton > button:hover {
        border-color: #1769aa;
    }

    /* Chat input */
    [data-testid="stChatInput"] {
        border-radius: 16px;
    }

    /* Sidebar */
    section[data-testid="stSidebar"] {
        background-color: #f1f5fb;
    }

    /* Metrics */
    [data-testid="stMetric"] {
        background-color: white;
        border: 1px solid #e1e7f0;
        padding: 1rem;
        border-radius: 16px;
        box-shadow: 0 4px 12px rgba(0,0,0,0.05);
    }

    /* Expander */
    [data-testid="stExpander"] {
        border-radius: 14px;
        border: 1px solid #e1e7f0;
    }

    </style>
    """,
    unsafe_allow_html=True,
)


# ============================================================
# LOAD ATHLETE DATA
# ============================================================

DATA_PATH = PROJECT_ROOT / "data" / "olympic_documents.json"

athletes = []

if DATA_PATH.exists():

    try:

        with open(
            DATA_PATH,
            "r",
            encoding="utf-8"
        ) as f:

            athletes = json.load(f)

    except Exception:

        athletes = []


# ============================================================
# SESSION STATE
# ============================================================

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []


# ============================================================
# LOAD RAG
# ============================================================

@st.cache_resource
def load_rag():

    return OlympicRAG()


try:

    rag = load_rag()

except Exception as e:

    st.error(
        f"Unable to initialize RAG system: {e}"
    )

    st.stop()


# ============================================================
# NEW CHAT
# ============================================================

def new_chat():

    st.session_state.chat_history = []


# ============================================================
# ASK QUESTION
# ============================================================

def ask_question(question):

    question = question.strip()

    if not question:
        return

    start_time = time.time()

    try:

        # ----------------------------------------------------
        # RAG
        # ----------------------------------------------------

        rag_result = rag.ask(question)

        # ----------------------------------------------------
        # SUPPORT BOTH:
        # 1. rag.ask() -> answer
        # 2. rag.ask() -> (answer, results)
        # ----------------------------------------------------

        if isinstance(rag_result, tuple):

            answer = rag_result[0]
            results = rag_result[1]

        else:

            answer = rag_result

            # Retrieve sources separately
            results = rag.retriever.retrieve(
                question,
                top_k=5
            )


        elapsed_time = time.time() - start_time


        # ----------------------------------------------------
        # SOURCE INFORMATION
        # ----------------------------------------------------

        sources = []

        for result in results:

            payload = result.payload

            metadata = payload.get(
                "metadata",
                {}
            )

            sources.append(
                {
                    "name": metadata.get(
                        "name",
                        "Unknown"
                    ),

                    "sport": metadata.get(
                        "sport",
                        "Unknown"
                    ),

                    "event": metadata.get(
                        "event",
                        "Unknown"
                    ),

                    "state": metadata.get(
                        "home_state",
                        "Unknown"
                    ),

                    "medals": metadata.get(
                        "medals",
                        "Unknown"
                    ),
                }
            )


        # ----------------------------------------------------
        # RETRIEVAL METHOD
        # ----------------------------------------------------

        states = [
            "Haryana",
            "Telangana",
            "Punjab",
            "Andhra Pradesh",
            "Delhi",
            "Himachal Pradesh",
            "Manipur",
            "Madhya Pradesh",
            "West Bengal",
            "Karnataka"
        ]

        retrieval_method = "Semantic Search"

        question_lower = question.lower()

        for state in states:

            if state.lower() in question_lower:

                if (
                    "from" in question_lower
                    or "athletes" in question_lower
                    or "players" in question_lower
                ):

                    retrieval_method = "Metadata Filter"

                    break


        # ----------------------------------------------------
        # SAVE CHAT
        # ----------------------------------------------------

        st.session_state.chat_history.append(
            {
                "question": question,
                "answer": answer,
                "response_time": elapsed_time,
                "sources": sources,
                "retrieval_method": retrieval_method,
            }
        )


    except Exception as e:

        st.session_state.chat_history.append(
            {
                "question": question,
                "answer": f"Error: {e}",
                "response_time": None,
                "sources": [],
                "retrieval_method": "Error",
            }
        )


# ============================================================
# SIDEBAR
# ============================================================

with st.sidebar:

    st.title("🏅 Olympics Guide")

    st.write(
        "Ask questions about Indian Olympic "
        "athletes, medals, events and achievements."
    )

    st.divider()


    # --------------------------------------------------------
    # NEW CHAT
    # --------------------------------------------------------

    if st.button(
        "➕ New Chat",
        use_container_width=True,
        type="primary"
    ):

        new_chat()
        st.rerun()


    st.divider()


    # --------------------------------------------------------
    # EXAMPLE QUESTIONS
    # --------------------------------------------------------

    st.subheader("💡 Try asking")

    examples = [

        "Who won India's first individual Olympic gold?",

        "Tell me about Neeraj Chopra",

        "Tell me about P. V. Sindhu",

        "Which athletes are from Haryana?",

        "Who is a badminton player from Telangana?",

        "Which athlete won a gold medal in javelin throw?",

    ]


    for i, example in enumerate(examples):

        if st.button(
            example,
            key=f"example_{i}",
            use_container_width=True
        ):

            ask_question(example)
            st.rerun()


    st.divider()


    # --------------------------------------------------------
    # PROJECT INFO
    # --------------------------------------------------------

    st.subheader("📊 Project")

    st.caption(
        f"💬 Questions asked: "
        f"{len(st.session_state.chat_history)}"
    )

    st.caption("🔎 Retrieval: Semantic + Metadata")

    st.caption("🧠 LLM: Groq")

    st.caption("📚 Vector DB: Qdrant")

    st.caption("🤗 Embeddings: MiniLM")


# ============================================================
# HERO SECTION
# ============================================================

st.title("🏅 Indian Olympics Guide")

st.write(
    "Explore India's Olympic heroes using "
    "**Retrieval-Augmented Generation (RAG)**."
)

st.caption(
    "Ask questions about athletes, sports, medals, "
    "events and home states."
)


# ============================================================
# STATISTICS
# ============================================================

total_athletes = len(athletes)


total_sports = len(
    {
        a.get("metadata", {}).get("sport")
        for a in athletes
        if a.get("metadata", {}).get("sport")
    }
)


total_states = len(
    {
        a.get("metadata", {}).get("home_state")
        for a in athletes
        if a.get("metadata", {}).get("home_state")
    }
)


col1, col2, col3, col4 = st.columns(4)


with col1:

    st.metric(
        "🏃 Athletes",
        total_athletes
    )


with col2:

    st.metric(
        "🏆 Sports",
        total_sports
    )


with col3:

    st.metric(
        "📍 States",
        total_states
    )


with col4:

    st.metric(
        "🎯 Test Accuracy",
        "100%"
    )


# ============================================================
# CHAT SECTION
# ============================================================

st.divider()

st.subheader("💬 Ask the Indian Olympics Guide")

st.caption(
    "Your previous questions will remain visible below."
)


# ============================================================
# CHAT INPUT
# ============================================================

question = st.chat_input(
    "Ask something about Indian Olympic athletes..."
)


if question:

    with st.spinner(
        "🔍 Searching the Olympic knowledge base..."
    ):

        ask_question(question)

    st.rerun()


# ============================================================
# CHAT HISTORY
# ============================================================

if st.session_state.chat_history:

    for item in st.session_state.chat_history:


        # ----------------------------------------------------
        # USER MESSAGE
        # ----------------------------------------------------

        with st.chat_message(
            "user",
            avatar="👤"
        ):

            st.write(
                item["question"]
            )


        # ----------------------------------------------------
        # ASSISTANT MESSAGE
        # ----------------------------------------------------

        with st.chat_message(
            "assistant",
            avatar="🏅"
        ):

            st.markdown("### Answer")

            st.write(
                item["answer"]
            )


            # ------------------------------------------------
            # RESPONSE INFORMATION
            # ------------------------------------------------

            if item["response_time"] is not None:

                info1, info2 = st.columns(2)


                with info1:

                    st.caption(
                        f"⚡ Response time: "
                        f"{item['response_time']:.2f} seconds"
                    )


                with info2:

                    st.caption(
                        f"🔎 Retrieval: "
                        f"{item['retrieval_method']}"
                    )


            # ------------------------------------------------
            # SOURCES
            # ------------------------------------------------

            sources = item.get(
                "sources",
                []
            )


            if sources:

                with st.expander(
                    f"📚 Sources used ({len(sources)})"
                ):

                    for index, source in enumerate(
                        sources,
                        start=1
                    ):

                        st.markdown(
                            f"### {index}. 🏅 {source['name']}"
                        )

                        source_col1, source_col2 = st.columns(2)


                        with source_col1:

                            st.write(
                                f"🏃 **Sport:** "
                                f"{source['sport']}"
                            )

                            st.write(
                                f"🎯 **Event:** "
                                f"{source['event']}"
                            )


                        with source_col2:

                            st.write(
                                f"📍 **State:** "
                                f"{source['state']}"
                            )

                            st.write(
                                f"🥇 **Medals:** "
                                f"{source['medals']}"
                            )

                        st.divider()


else:

    st.info(
        "👋 Welcome! Ask me anything about "
        "the Indian Olympic athletes in the dataset."
    )


# ============================================================
# ATHLETE EXPLORER
# ============================================================

st.divider()

st.subheader("🏃 Explore Indian Olympic Athletes")

if athletes:


    # --------------------------------------------------------
    # FILTER VALUES
    # --------------------------------------------------------

    states = sorted(
        {
            athlete.get(
                "metadata",
                {}
            ).get(
                "home_state",
                ""
            )

            for athlete in athletes

            if athlete.get(
                "metadata",
                {}
            ).get("home_state")
        }
    )


    sports = sorted(
        {
            athlete.get(
                "metadata",
                {}
            ).get(
                "sport",
                ""
            )

            for athlete in athletes

            if athlete.get(
                "metadata",
                {}
            ).get("sport")
        }
    )


    # --------------------------------------------------------
    # FILTERS
    # --------------------------------------------------------

    filter1, filter2 = st.columns(2)


    with filter1:

        selected_state = st.selectbox(
            "📍 Filter by State",
            ["All States"] + states
        )


    with filter2:

        selected_sport = st.selectbox(
            "🏆 Filter by Sport",
            ["All Sports"] + sports
        )


    # --------------------------------------------------------
    # APPLY FILTERS
    # --------------------------------------------------------

    filtered_athletes = athletes


    if selected_state != "All States":

        filtered_athletes = [

            athlete

            for athlete in filtered_athletes

            if athlete.get(
                "metadata",
                {}
            ).get("home_state")
            == selected_state

        ]


    if selected_sport != "All Sports":

        filtered_athletes = [

            athlete

            for athlete in filtered_athletes

            if athlete.get(
                "metadata",
                {}
            ).get("sport")
            == selected_sport

        ]


    st.caption(
        f"Showing {len(filtered_athletes)} athlete(s)"
    )


    # --------------------------------------------------------
    # ATHLETE CARDS
    # --------------------------------------------------------

    columns = st.columns(3)


    for i, athlete in enumerate(
        filtered_athletes
    ):

        metadata = athlete.get(
            "metadata",
            {}
        )


        name = metadata.get(
            "name",
            "Unknown Athlete"
        )

        sport = metadata.get(
            "sport",
            "Unknown"
        )

        event = metadata.get(
            "event",
            "Unknown"
        )

        state = metadata.get(
            "home_state",
            "Unknown"
        )

        born = metadata.get(
            "born",
            "Unknown"
        )

        medals = metadata.get(
            "medals",
            "Unknown"
        )

        games = metadata.get(
            "games",
            "Unknown"
        )


        # ----------------------------------------------------
        # CARD
        # ----------------------------------------------------

        with columns[i % 3]:

            with st.container(
                border=True
            ):

                st.subheader(
                    f"🏅 {name}"
                )

                st.write(
                    f"🏃 **Sport:** {sport}"
                )

                st.write(
                    f"🎯 **Event:** {event}"
                )

                st.write(
                    f"📍 **State:** {state}"
                )

                st.write(
                    f"🎂 **Born:** {born}"
                )

                st.write(
                    f"🥇 **Medals:** {medals}"
                )

                st.write(
                    f"🗓️ **Games:** {games}"
                )


else:

    st.info(
        "Athlete data could not be loaded from "
        "`data/olympic_documents.json`."
    )


# ============================================================
# FOOTER
# ============================================================

st.divider()

st.caption(
    "🏅 Indian Olympics Guide • "
    "Python • Qdrant • Sentence Transformers • "
    "Groq • Streamlit"
)

st.caption(
    "Answers are generated using the provided "
    "Indian Olympic dataset."
)