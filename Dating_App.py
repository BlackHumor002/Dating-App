import streamlit as st

st.set_page_config(page_title="TrueConnect - Chat", page_icon="💙")

st.title("💙 TrueConnect - Chat")
st.subheader("Die Konversation")

# Chat-Verlauf initialisieren, falls noch nicht vorhanden
if "messages" not in st.session_state:
    st.session_state.messages = [
        {"role": "assistant",
         "content": "Hey! Cool, dass wir gematcht haben. Deine Antwort zur Pizza Hawaii fand ich mega spannend. Was macht dich sonst so aus?"}
    ]

# Den bisherigen Chat-Verlauf anzeigen
for message in st.session_state.messages:
    # "assistant" simulieren wir hier als die andere Person, "user" bist du
    avatar = "👤" if message["role"] == "assistant" else "💬"
    with st.chat_message(message["role"], avatar=avatar):
        st.markdown(message["content"])

# Eingabefeld für normale Nachrichten
if prompt := st.chat_input("Schreibe eine Nachricht..."):
    # Nachricht zum Verlauf hinzufügen und anzeigen
    st.session_state.messages.append({"role": "user", "content": prompt})
    st.rerun()

st.divider()

# Der "Anti-Oberflächlichkeits-Sticker"
st.markdown("### Notbremse")
if st.button("🛑 Sticker senden: 'Hey, du bist mir zu oberflächlich!'"):
    # Das sendet eine vordefinierte Nachricht (später kann das ein echtes Bild sein)
    sticker_text = "*(Sticker gesendet)* 🛑 **Hey, du bist mir zu oberflächlich!**"
    st.session_state.messages.append({"role": "user", "content": sticker_text})

    # System-Nachricht hinzufügen, dass der Match aufgelöst wurde
    st.session_state.messages.append(
        {"role": "assistant", "content": "*(System: Verbindung wurde getrennt. Der Chat ist beendet.)*"})
    st.rerun()