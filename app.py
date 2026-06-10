import streamlit as st

st.title("Tính Thu Nhập Bình Quân Đầu Người")

tong_thu_nhap = st.number_input("Tổng thu nhập", min_value=0.0)

dan_so = st.number_input("Dân số", min_value=1)

if st.button("Tính"):

    ket_qua = tong_thu_nhap / dan_so

    st.success(f"Thu nhập bình quân đầu người: {ket_qua:,.0f}")
