#1. Import thư viện

import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
#2. Tạo dữ liệu sinh viên

data = {
    "Họ và tên": [
        "Nguyễn Văn An",
        "Trần Thị Bình",
        "Lê Văn Cường",
        "Phạm Thị Dung",
        "Hoàng Văn Đức",
        "Vũ Thị Hà",
        "Đặng Văn Khánh",
        "Bùi Thị Lan",
        "Đỗ Văn Minh",
        "Nguyễn Thị Ngọc"
    ],

    "Điểm chuyên cần": [9, 8, 10, 7, 9, 8, 10, 9, 7, 8],
    "Điểm giữa kỳ": [8, 7, 9, 6, 8, 7, 9, 8, 6, 7],
    "Điểm cuối kỳ": [9, 8, 9, 7, 8, 9, 10, 8, 7, 8]
}

df = pd.DataFrame(data)
#3. Tính điểm tổng kết

df["Tong_ket"] = (
    df["Điểm chuyên cần"] * 0.2
    + df["Điểm giữa kỳ"] * 0.3
    + df["Điểm cuối kỳ"] * 0.5
).round(2)


#4. Xếp loại sinh viên

def xep_loai(diem):

    if diem >= 8.5:
        return "Giỏi"

    elif diem >= 7.0:
        return "Khá"

    elif diem >= 5.0:
        return "Trung bình"

    else:
        return "Yếu"


df["Xep_loai"] = df["Tong_ket"].apply(xep_loai)
#5. Tạo tiêu đề website

st.set_page_config(
    page_title="Quản lý điểm sinh viên",
    layout="wide"
)

st.title("QUẢN LÝ ĐIỂM SINH VIÊN")

st.subheader("Bảng điểm của 10 sinh viên")

st.dataframe(df, hide_index=True, width="stretch")
#6. Thống kê dữ liệu

diem_trung_binh = df["Tong_ket"].mean()

diem_cao_nhat = df["Tong_ket"].max()
diem_thap_nhat = df["Tong_ket"].min()

so_sinh_vien_dat = (df["Tong_ket"] >= 5).sum()

# Tìm sinh viên có điểm cao nhất và thấp nhất

sv_cao_nhat = df[df["Tong_ket"] == diem_cao_nhat]
sv_thap_nhat = df[df["Tong_ket"] == diem_thap_nhat]


# Hiển thị thống kê

st.subheader("Thống kê kết quả học tập")

col1, col2 = st.columns(2)

with col1:
    st.metric("Điểm trung bình", round(diem_trung_binh, 2))

with col2:
    st.metric("Số sinh viên đạt", int(so_sinh_vien_dat))

st.write(
    "Sinh viên có điểm cao nhất:",
    ", ".join(sv_cao_nhat["Họ và tên"]),
    "-", diem_cao_nhat
)

st.write(
    "Sinh viên có điểm thấp nhất:",
    ", ".join(sv_thap_nhat["Họ và tên"]),
    "-", diem_thap_nhat
)
#7. Chọn sinh viên và xem thông tin

st.subheader("Tra cứu điểm sinh viên")

ten_sinh_vien = st.selectbox(
    "Chọn sinh viên:",
    df["Họ và tên"]
)

# Lấy thông tin sinh viên được chọn

sinh_vien = df[
    df["Họ và tên"] == ten_sinh_vien
].iloc[0]

# Hiển thị điểm của sinh viên

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric(
        "Chuyên cần",
        sinh_vien["Điểm chuyên cần"]
    )

with col2:
    st.metric(
        "Giữa kỳ",
        sinh_vien["Điểm giữa kỳ"]
    )

with col3:
    st.metric(
        "Cuối kỳ",
        sinh_vien["Điểm cuối kỳ"]
    )

with col4:
    st.metric(
        "Tổng kết",
        sinh_vien["Tong_ket"]
    )

st.write("Xếp loại:", sinh_vien["Xep_loai"])
#8. Biểu đồ điểm tổng kết

st.subheader("Biểu đồ điểm tổng kết của sinh viên")

fig, ax = plt.subplots(figsize=(10, 5))

ax.barh(
    df["Họ và tên"],
    df["Tong_ket"]
)

ax.set_title("ĐIỂM TỔNG KẾT CỦA 10 SINH VIÊN")
ax.set_xlabel("Điểm tổng kết")
ax.set_ylabel("Họ và tên")

ax.set_xlim(0, 10)

ax.invert_yaxis()

fig.tight_layout()

st.pyplot(fig)

plt.close(fig)
#9. Thông tin người tạo ứng dụng

st.divider()

st.caption(
    "Người tạo ứng dụng: [Họ và tên của bạn] | MSSV: [Mã số sinh viên]"
)
