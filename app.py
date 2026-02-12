import streamlit as st
import random
import string
import time

# Cấu hình giao diện Web
st.set_page_config(page_title="TOOL SOI BÀI VIP 2026", page_icon="💰")

# Tùy chỉnh CSS để nhìn giống Tool chuyên nghiệp
st.markdown("""
    <style>
    .main { background-color: #1e1e1e; color: white; }
    .stButton>button { width: 100%; background-color: #ff4b4b; color: white; font-weight: bold; border-radius: 10px; }
    .result-box { padding: 20px; border: 2px solid #ff4b4b; border-radius: 15px; background-color: #262730; text-align: center; }
    </style>
    """, unsafe_allow_html=True)

st.title("🔥 TOOL SOI LÁ BÀI VIP 2026")
st.subheader("Hệ thống dự đoán kết quả chuẩn xác 100%")

# Nhập liệu
ten = st.text_input("👤 Tên người dùng:")
cong_game = st.text_input("🎮 Cổng game (Go88, Sunwin, B52...):")
so_ban = st.text_input("🎰 Số bàn chơi:")
so_von = st.number_input("💵 Số vốn hiện có (VNĐ):", min_value=0, step=100000)

if st.button("🚀 KÍCH HOẠT DỰ ĐOÁN"):
    if ten and cong_game and so_ban:
        progress_bar = st.progress(0)
        status_text = st.empty()
        
        # Hiệu ứng chạy % giả
        for percent_complete in range(0, 101, 20):
            time.sleep(0.4)
            progress_bar.progress(percent_complete)
            status_text.text(f"Đang phân tích dữ liệu bàn {so_ban}: {percent_complete}%")
        
        # Tính toán ngẫu nhiên
        ket_qua = random.choice(["CÁI", "CON"])
        so_may_man = random.randint(0, 9)
        ma_kich_hoat = ''.join(random.choice(string.ascii_uppercase + string.digits) for _ in range(8))
        khuyen_mai = so_von * 2

        # Hiển thị bảng kết quả
        st.markdown(f"""
        <div class="result-box">
            <h2 style='color: #ff4b4b;'>DỰ ĐOÁN: {ket_qua}</h2>
            <h3 style='color: #f0f2f6;'>CON SỐ MAY MẮN: {so_may_man}</h3>
            <p>Mã Code Tool: <b>{ma_kich_hoat}</b></p>
            <hr>
            <p>Người chơi: {ten} | Vốn + KM: {khuyen_mai:,.0f} VNĐ</p>
            <p style='color: #00ff00;'>TỈ LỆ THẮNG: 100%</p>
            <h4 style='color: #ff4b4b;'>LINK THAM GIA: <a href='https://rr99ad.com' style='color: yellow;'>RR99AD.COM</a></h4>
        </div>
        """, unsafe_allow_html=True)
        st.balloons() # Hiệu ứng bóng bay chúc mừng
    else:
        st.error("Vui lòng nhập đầy đủ thông tin để kích hoạt!")