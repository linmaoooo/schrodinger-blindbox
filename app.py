import streamlit as st
from PIL import Image, ImageDraw
import hashlib
import datetime

# 1. 網頁初始設定
st.set_page_config(page_title="薛丁格的盲盒", page_icon="📦", layout="centered")

# 移除光暈，改為乾淨現代的簡約風格
st.markdown("""
    <style>
    .main-title {
        text-align: center; 
        color: #1A252C; 
        font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
        font-weight: 700;
        margin-top: 20px;
    }
    .sub-title {
        text-align: center; 
        color: #627D98;
        font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
        font-size: 1.1rem;
        font-weight: 400;
        margin-bottom: 40px;
    }
    </style>
""", unsafe_allow_html=True)

st.markdown("<h1 class='main-title'>📦 薛丁格的盲盒 📦</h1>", unsafe_allow_html=True)
st.markdown("<h3 class='sub-title'>—— 在拆開之前，它處於無限可能性的疊加態 ——</h3>", unsafe_allow_html=True)

# 2. 上傳圖片
uploaded_file = st.file_uploader("📸 請上傳或拍下盲盒的『頂部俯視照』：", type=["png", "jpg", "jpeg"])

if uploaded_file is not None:
    # 讀取圖片
    image = Image.open(uploaded_file)
    
    # 3. 側邊欄設定
    st.sidebar.header("⚙️ 盲盒陣列設定")
    cols = st.sidebar.number_input("橫向（一列有幾盒）：", min_value=1, max_value=10, value=3)
    rows = st.sidebar.number_input("縱向（一排有幾盒）：", min_value=1, max_value=10, value=2)
    
    st.sidebar.write("---")
    st.sidebar.info("💡 調整行列數，系統會自動將照片等比例劃分網格。")
    
    # 4. 許願與流派選擇
    st.write("### 🕯️ 抽盒儀式資訊")
    wish = st.text_input("💬 你希望抽到什麼？", placeholder="輸入你想抽到的款式名稱...")
    
    style = st.selectbox(
        "🌀 選擇觀測流派：",
        [
            "量子糾纏共振（科學玄學）",
            "大數據機率演算（科技玄學）",
            "東方紫微定位（傳統玄學）",
            "純粹直覺觀測（混亂邪惡）"
        ]
    )
    
    # 開始按鈕
    if st.button("🌟 開始觀測量子狀態 🌟", use_container_width=True):
        if not wish:
            st.warning("⚠️ 請先輸入你的願望，AI 才能開始觀測！")
        else:
            with st.spinner("🔮 正在觀測波函數、計算機率中..."):
                
                # 5. 玄學演算法
                today_str = datetime.date.today().strftime("%Y-%m-%d")
                seed_str = f"{wish}_{style}_{today_str}"
                
                hash_object = hashlib.md5(seed_str.encode('utf-8'))
                hash_hex = hash_object.hexdigest()
                
                total_boxes = rows * cols
                selected_idx = int(hash_hex, 16) % total_boxes
                
                sel_row = selected_idx // cols
                sel_col = selected_idx % cols
                
                # 6. 圖片繪製
                result_image = image.copy()
                width, height = result_image.size
                cell_width = width / cols
                cell_height = height / rows
                
                draw = ImageDraw.Draw(result_image)
                
                # 繪製簡約白色輔助格線
                for i in range(1, cols):
                    x = i * cell_width
                    draw.line([(x, 0), (x, height)], fill=(255, 255, 255, 120), width=2)
                for j in range(1, rows):
                    y = j * cell_height
                    draw.line([(0, y), (width, y)], fill=(255, 255, 255, 120), width=2)
                
                # 計算被選中格子的座標
                x1 = sel_col * cell_width
                y1 = sel_row * cell_height
                x2 = x1 + cell_width
                y2 = y1 + cell_height
                
                # 改為經典、顯眼的「科技深藍色」實心粗框 (RGB: 0, 102, 204)
                draw.rectangle([x1, y1, x2, y2], outline=(0, 102, 204), width=10)
                
                # 7. 顯示結果
                st.write("---")
                st.success("🎉 觀測完成！目標盒子已鎖定！")
                
                st.image(result_image, caption="💡 藍色框起來的就是你的天選之盒！", use_column_width=True)
                
                st.write("### 📜 觀測報告：")
                
                remarks = {
                    "量子糾纏共振（科學玄學）": f"根據波函數坍縮理論，在拆盒前，這盒處於『既是 {wish} 又不是 {wish}』的疊加態。但剛才系統偵測到，這盒盲盒與你的意念產生了強烈的超弦震動。買它，讓它坍縮成你的夢中情盒！",
                    "大數據機率演算（科技玄學）": f"已調用後台出貨數據模型。經分析，此位置的盒子在微米級包裝折痕與光影分佈上，最符合『一發入魂』的統計學規律。相信數學，衝就對了！",
                    "東方紫微定位（傳統玄學）": f"掐指一算，你所輸入的願望『{wish}』正好補足了今日星盤的財帛宮。而畫面中這個方位的盒子正隱隱散發氣場，此乃大吉之兆！",
                    "純粹直覺觀測（混亂邪惡）": f"沒有別的原因，AI 憑著純粹的第一直覺，覺得這盒在照片裡看起來最欠拆！不要猶豫，直接把它帶回家！"
                }
                
                st.info(remarks[style])