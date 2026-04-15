import streamlit as st
import pandas as pd
import numpy as np
from streamlit_echarts import st_echarts

st.set_page_config(page_title="Dashboard ECharts", layout="wide")

# ================= DATA DUMMY =================
@st.cache_data
def load_data():
    dates = pd.date_range(start="2026-01-01", periods=30, freq="D")
    df = pd.DataFrame({
        "Tanggal": dates,
        "Penjualan": np.random.randint(100, 300, size=30),
        "Pengunjung": np.random.randint(500, 1500, size=30),
        "Konversi": np.random.uniform(0.05, 0.20, size=30)
    })
    return df

df = load_data()

# ================= SIDEBAR FILTER =================
with st.sidebar:
    st.header("🎮 Kontrol")
    kategori = st.selectbox("Pilih Kategori", ["Produk A", "Produk B", "Produk C"])
    rentang_tanggal = st.date_input("Rentang Waktu", [df["Tanggal"].min(), df["Tanggal"].max()])

# ================= HEADER =================
st.title(f"📊 Dashboard Performa - {kategori}")
st.markdown("---")

# ================= ROW 1: METRICS =================
col1, col2, col3 = st.columns(3)
col1.metric("Total Penjualan", f"{df['Penjualan'].sum():,}", "↑ 12%")
col2.metric("Rata-rata Pengunjung", f"{int(df['Pengunjung'].mean()):,}", "↓ 3%")
col3.metric("Konversi Rata-rata", f"{df['Konversi'].mean():.2%}", "↑ 0.5%")

# ================= ROW 2: LINE CHART + BAR CHART =================
col_left, col_right = st.columns(2)

with col_left:
    st.subheader("📈 Tren Penjualan")
    options_line = {
        "xAxis": {
            "type": "category",
            "data": df["Tanggal"].dt.strftime("%d %b").tolist(),
        },
        "yAxis": {"type": "value"},
        "series": [
            {
                "data": df["Penjualan"].tolist(),
                "type": "line",
                "smooth": True,
                "lineStyle": {"color": "#5470c6", "width": 3},
                "areaStyle": {"color": "rgba(84,112,198,0.2)"},
            }
        ],
        "tooltip": {"trigger": "axis"},
        "grid": {"bottom": "20%"},
    }
    st_echarts(options=options_line, height="400px")

with col_right:
    st.subheader("📊 Top 5 Hari Pengunjung")
    top_5 = df.nlargest(5, "Pengunjung")
    options_bar = {
        "xAxis": {
            "type": "category",
            "data": top_5["Tanggal"].dt.strftime("%d %b").tolist(),
        },
        "yAxis": {"type": "value"},
        "series": [
            {
                "data": top_5["Pengunjung"].tolist(),
                "type": "bar",
                "itemStyle": {"color": "#fac858"},
            }
        ],
        "tooltip": {"trigger": "axis"},
    }
    st_echarts(options=options_bar, height="400px")

# ================= ROW 3: PIE CHART & DATA TABLE =================
col_bottom1, col_bottom2 = st.columns([1, 2])

with col_bottom1:
    st.subheader("🥧 Proporsi Konversi")
    # Simulasi data pie
    pie_data = [
        {"value": len(df[df["Konversi"] > 0.15]), "name": "Tinggi (>15%)"},
        {"value": len(df[(df["Konversi"] >= 0.10) & (df["Konversi"] <= 0.15)]), "name": "Sedang (10-15%)"},
        {"value": len(df[df["Konversi"] < 0.10]), "name": "Rendah (<10%)"},
    ]
    options_pie = {
        "tooltip": {"trigger": "item"},
        "legend": {"orient": "vertical", "left": "left"},
        "series": [
            {
                "name": "Konversi",
                "type": "pie",
                "radius": "60%",
                "data": pie_data,
                "emphasis": {
                    "itemStyle": {
                        "shadowBlur": 10,
                        "shadowOffsetX": 0,
                        "shadowColor": "rgba(0, 0, 0, 0.5)",
                    }
                },
            }
        ],
    }
    st_echarts(options=options_pie, height="300px")

with col_bottom2:
    st.subheader("📋 Data Mentah")
    st.dataframe(
        df.style.highlight_max(subset=["Penjualan", "Pengunjung"], color="#d4f1f9"),
        use_container_width=True,
        hide_index=True
    )

st.caption("Dashboard dibuat dengan ❤️ menggunakan Streamlit + Apache ECharts")
