import streamlit as st

# ตั้งค่าเว็บไซต์
st.set_page_config(
    page_title="THEME PARK TICKET BOOKING",
    page_icon="🎢"
)

# กำหนดราคาตั๋ว
prices = {
    "Child": 150,
    "Adult": 250,
    "VIP": 400
}

# แสดงหัวข้อเว็บไซต์
st.title("🎢 THEME PARK TICKET BOOKING")
st.write("ระบบจำหน่ายบัตรเข้าสวนสนุกออนไลน์")

st.divider()

# แสดงประเภทตั๋ว
st.subheader("ประเภทตั๋ว")
col1, col2, col3 = st.columns(3)

with col1:
    st.info("Child")
    st.write("150 บาท")

with col2:
    st.info("Adult")
    st.write("250 บาท")

with col3:
    st.info("VIP")
    st.write("400 บาท")

st.divider()

# แบบฟอร์มสั่งซื้อ
st.subheader("แบบฟอร์มสั่งซื้อ")
name = st.text_input("ชื่อผู้ซื้อ")
ticket = st.selectbox(
    "เลือกประเภทตั๋ว",
    ["Child", "Adult", "VIP"]
)

quantity = st.number_input(
    "จำนวนตั๋ว",
    min_value=1,
    max_value=10,
    value=1
)

# คำนวณราคาตั๋ว
price = prices[ticket]
total = price * quantity

st.write("ราคาต่อตั๋ว: ", price, "บาท")
st.write("จำนวน: ", quantity, "ใบ")
st.subheader(f"ยอดรวม {total:,} บาท")

st.divider()

# การยืนยันคำสั่งซื้อ
if st.button("ยืนยันการสั่งซื้อ"):
    if name.strip() == "":
        st.error("กรุณากรอกชื่อผู้ซื้อ")
    else:
        st.success("สั่งซื้อบัตรเข้าสวนสนุกเรียบร้อยแล้ว!")

        st.subheader("สรุปคำสั่งซื้อ")

        st.write("ชื่อผู้ซื้อ:", name)
        st.write("ประเภทตั๋ว:", ticket)
        st.write("จำนวน:", quantity, "ใบ")
        st.write("ราคาต่อตั๋ว:", price, "บาท")

        st.success(f"ยอดชำระ {total:,} บาท")

st.caption("THEME PARK TICKET BOOKING")
