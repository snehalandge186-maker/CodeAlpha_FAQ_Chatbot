import streamlit as st

st.set_page_config(
    page_title="Smart FAQ Chatbot",
    page_icon="🤖",
    layout="centered"
)

st.title("🤖 Smart FAQ Chatbot")
st.write("Your virtual assistant – Ask me anything!")

faq = {
    "codealpha": "CodeAlpha provides internship opportunities to students.",
    "internship": "An internship gives practical work experience and helps improve skills.",
    "python": "Python is a popular programming language used in AI, ML and web development.",
    "artificial intelligence": "Artificial Intelligence enables machines to perform tasks that usually require human intelligence.",
    "machine learning": "Machine Learning is a branch of AI that helps computers learn from data.",
    "projects": "Projects help students gain practical knowledge and improve their technical skills.",
    "contact": "You can contact the organization through its official website.",
    "duration": "Internship duration depends on the program and its guidelines.",
    "certificate": "Certificate eligibility depends on completing the internship requirements."
}

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])

question = st.chat_input("Ask your question here...")

if question:
    st.session_state.messages.append(
        {"role": "user", "content": question}
    )

    answer = "Sorry, I couldn't find an answer. Please try asking another question."

    for keyword, response in faq.items():
        if keyword in question.lower():
            answer = response
            break

    st.session_state.messages.append(
        {"role": "assistant", "content": answer}
    )

    st.rerun()

if st.button("Clear Chat"):
    st.session_state.messages = []
    st.rerun()