import streamlit as st

# 1. ページの設定
st.set_page_config(page_title="Simplus 調理ナビ", page_icon="🍳", layout="centered")

# タイトル
st.title("🍳 Simplus ノンフライヤー調理ナビ")
st.caption("公式取扱説明書（13ページ）の確定データに基づく専用アプリ")

# 2. 公式データの定義
recipe_data = {
    "冷凍フライドポテト": {
        "weight": "150 〜 360 g",
        "time": "18 〜 25 分",
        "temp": "200 ℃",
        "turn": "1 〜 2 回"
    },
    "とんかつ／ステーキ": {
        "weight": "150 〜 300 g",
        "time": "8 〜 15 分",
        "temp": "200 ℃",
        "turn": "1 〜 2 回"
    },
    "唐揚げ": {
        "weight": "200 〜 360 g",
        "time": "20 〜 25 分",
        "temp": "180 ℃",
        "turn": "1 〜 2 回"
    },
    "エビフライ": {
        "weight": "200 〜 400 g",
        "time": "10 〜 15 分",
        "temp": "180 ℃",
        "turn": "1 〜 2 回"
    },
    "鶏肉と野菜のグリル": {
        "weight": "300 〜 500 g",
        "time": "20 〜 25 分",
        "temp": "180 ℃",
        "turn": "1 〜 2 回"
    },
    "カップケーキ": {
        "weight": "100 〜 380 g",
        "time": "12 〜 15 分",
        "temp": "180 ℃",
        "turn": "なし（ / ）"
    }
}

# 3. 食材選択セレクトボックス
selected_food = st.selectbox(
    "調理する食材を選択してください：",
    options=list(recipe_data.keys())
)

# 4. 選択されたデータの表示
if selected_food:
    data = recipe_data[selected_food]
    
    st.markdown(f"## 📋 {selected_food} の調理基準")
    
    # 視覚的に見やすいカード型のレイアウト
    col1, col2 = st.columns(2)
    with col1:
        st.metric(label="🌡️ 調理温度", value=data["temp"])
        st.metric(label="⏳ 調理時間", value=data["time"])
    with col2:
        st.metric(label="⚖️ 重量目安", value=data["weight"])
        st.metric(label="🔄 裏返し回数", value=data["turn"])

st.markdown("---")

# 5. 公式の注意事項を常時表示
st.markdown("### ⚠️ 公式取扱説明書の注意事項")
st.warning("""
- **冷凍調理物の扱い:** 冷凍されている調理物は自然解凍し、水気を拭き取ってから調理してください。
- **条件の変動:** こちらの表はあくまで目安です。食材の大きさや形などによって調理条件は異なります。材料の大きさ、数量を見ながら、必ず調理具合を確認しつつ調節してください。
- **配置・下処理:** - 調理物はできるだけ大きさ・厚みをそろえてください。
    - 身の厚い魚や肉は、切れ目を入れて調理すると熱の通りが良くなります。
    - 熱を加えると反れるもの（イカなど）は、ヒーターに触れないよう串を通してください。
- **油の使用:** 調理物によっては少量の油を吹きかけて調理してください。
- **容量の制限:** 膨らむ調理物の場合は、材料を容器のMAX容量の半分以下の量にしてください。
""")
