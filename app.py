import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
# Cấu hình trang
st.set_page_config(page_title="Quản lý điểm sinh viên", layout="centered")
# Tiêu đề ứng dụng
st.title("QUẢN LÝ ĐIỂM SINH VIÊN")
#1.Tạo DataFrame
data = {"Họ tên": ["Hoa", "Lan", "Mai", "Trâm", "Ngọc", "Vy", "Bình", "Bảo", "Phúc", "Trang"],
        "Chuyên cần": [8.0, 8.5, 9.0, 7.0, 7.5, 6.5, 9.0, 8.0, 9.5, 7.0],
        "Giữa kỳ": [7.5, 8.0, 6.5, 9.0, 7.0, 6.0, 8.5, 6.5, 9.0, 7.0],
        "Cuối kỳ": [8.0, 8.5, 6.5, 9.5, 7.5, 6.0, 8.5, 7.5, 8.0, 9.5]}
df = pd.DataFrame(data)
df.index = range(1, len(df) + 1)
#2. Tính điểm tổng kết và Xếp loại
df["Tổng kết"] = (0.2 * df["Chuyên cần"] + 0.3 * df["Giữa kỳ"] + 0.5 * df["Cuối kỳ"]).round(2)
def xep_loai(diem):
    if diem >= 8.5:
        return "Giỏi"
    elif diem >= 7.0:
        return "Khá"
    elif diem >= 5.0:
        return "Trung bình"
    else:
        return "Yếu"
df["Xếp loại"] = df["Tổng kết"].apply(xep_loai)
# Hiển thị bảng điểm
st.subheader("1. Bảng điểm sinh viên")
st.dataframe(df, use_container_width=True, hide_index=False)
#3. Thống kê
st.subheader("2. Thống kê chung")
diem_tb = df["Tổng kết"].mean()
sv_cao_nhat = df.loc[df["Tổng kết"].idxmax()]
sv_thap_nhat = df.loc[df["Tổng kết"].idxmin()]
so_sv_dat = (df["Tổng kết"] >= 5.0).sum()
col1, col2 = st.columns(2)
with col1:
    st.metric("Điểm trung bình của lớp", f"{diem_tb:.2f}")
    st.metric("Số sinh viên đạt (≥ 5.0)", f"{so_sv_dat}/{len(df)}")
with col2:
    st.success(f"**Cao nhất:** {sv_cao_nhat['Họ tên']} ({sv_cao_nhat['Tổng kết']} - {sv_cao_nhat['Xếp loại']})")
    st.warning(f"**Thấp nhất:** {sv_thap_nhat['Họ tên']} ({sv_thap_nhat['Tổng kết']} - {sv_thap_nhat['Xếp loại']})")
#4. Danh sách xổ xuống (Selectbox) xem điểm từng sinh viên
st.subheader("3. Tra cứu điểm sinh viên")
chon_sv = st.selectbox("Chọn sinh viên:", df["Họ tên"])
thong_tin_sv = df[df["Họ tên"] == chon_sv].iloc[0]
c1, c2, c3, c4, c5 = st.columns(5)
c1.metric("Chuyên cần", thong_tin_sv["Chuyên cần"])
c2.metric("Giữa kỳ", thong_tin_sv["Giữa kỳ"])
c3.metric("Cuối kỳ", thong_tin_sv["Cuối kỳ"])
c4.metric("Tổng kết", thong_tin_sv["Tổng kết"])
c5.metric("Xếp loại", thong_tin_sv["Xếp loại"])
#5. Biểu đồ cột
st.subheader("4. Biểu đồ điểm tổng kết")
fig, ax = plt.subplots(figsize=(8, 4.5))
ax.barh(df["Họ tên"], df["Tổng kết"], color="#5B9BD5")
ax.invert_yaxis()
ax.set_title("Điểm tổng kết của 10 sinh viên", fontweight="bold")
ax.set_xlabel("Điểm tổng kết")
ax.set_xlim(0, 10)
ax.grid(axis="x", linestyle="--", alpha=0.5)
st.pyplot(fig)
# 6. Thông tin người tạo ở cuối trang với kích thước chữ nhỏ
st.markdown("---")
st.caption("Người thực hiện: Lương Thị Ngọc Trâm - MSSV: 082308008786")
