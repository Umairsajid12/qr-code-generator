import streamlit as st
import qrcode

# Page configuration
st.set_page_config(page_title="QR GEN", page_icon="QR GEN.png")

# Title
st.title("QR CODE GENERATOR")

# Input box
qr_data = st.text_input("Enter the link to generate QR code")

# Button
if st.button("Generate QR Code"):
    if qr_data:
        img = qrcode.make(qr_data)
        img.save("random.png")
        st.image("random.png")
    else:
        st.warning("Please enter data to generate the QR code")

# Footer
st.write("All copy rights reserved © 2023 Hamza Ali")

