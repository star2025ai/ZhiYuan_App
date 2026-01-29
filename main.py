import streamlit as st
import random
import time

# 1. 页面配置：移动端优先布局
st.set_page_config(
    page_title="智远 - 自己的财，自己理",
    page_icon="🧭",
    layout="centered"
)

# 2. 深度定制 UI
st.markdown("""
    <style>
    .stApp { background-color: #FFFFFF; }
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    
    .stButton>button {
        width: 100%;
        border-radius: 12px;
        background-color: #1E1E1E;
        color: white;
        height: 3.5rem;
        font-size: 1.1rem;
        font-weight: 500;
        border: none;
        margin-top: 10px;
    }
    
    .footer-text {
        text-align: center;
        color: #333333;
        font-size: 1rem;
        font-weight: 600;
        margin-top: 50px;
        padding-bottom: 20px;
        letter-spacing: 1px;
    }
    </style>
    """, unsafe_allow_html=True)

# 3. 【核心认知库】 - 严格执行只增不减原则
# 以后新增加的内容直接添加到此列表末尾
COGNITION_BASE = [
    "钱是最自由的工具，但前提是，你是它的主人，而不是奴隶。",
    "投资的第一原则是保护本金。没有保险的投资是在裸奔。",
    "普通人最好的杠杆是自己的专业技能，投资只是现金流的放大器。",
    "如果你看不懂一个生意，不要买它的股票。从 ETF 宽基指数开始，分享国运。",
    "环境决定意志力，习惯决定命运，认知决定财富。",
    "理财不是为了发财，而是为了拥有随时对不喜欢的生活说‘不’的权利。",
    "复利需要时间，前提是我们要一直留在桌面上。"
]

# 4. 主界面
st.title("🧭 智远 (Zhi Yuan)")
st.caption("“财富不是终点，自由才是。”")

# 5. 侧边栏：灵感碎片
with st.sidebar:
    st.header("💡 认知碎片")
    # 随机展示一条认知
    st.write(f"“{random.choice(COGNITION_BASE)}”")
    st.markdown("---")
    st.info("独立思考，数据说话。")

# 6. 核心功能：财富盘点
st.markdown("### 📝 财富盘点")
st.write("你好，财富主理人。咱们用逻辑盘一盘目前的底子。")

with st.container():
    expense = st.number_input("平均每月支出 (元)", min_value=1, value=5000, step=500)
    cash = st.slider("随取随用的备用金 (元)", 0, 200000, 10000, step=1000)
    
    has_insurance = st.segmented_control(
        "保险防火墙", 
        options=["尚未配置", "已经搞定"], 
        default="尚未配置"
    )
    
    debt = st.number_input("高息负债总额 (元)", min_value=0, value=0, step=1000)

    st.markdown(" ") 
    
    if st.button("开始逻辑盘算"):
        with st.status("正在过逻辑...", expanded=False) as status:
            time.sleep(0.8)
            status.update(label="盘算清楚了！", state="complete", expanded=True)
            
            months_covered = cash / expense if expense > 0 else 0
            
            st.markdown("#### 📊 智远的反馈")
            
            if debt > 0:
                st.error(f"⚠️ **优先级提醒：** 先处理这 {debt} 元高息债。在理财逻辑里，清债的收益率是最高的。")
                st.caption(f"正如所说：{COGNITION_BASE[0]}") # 引用第一条：不做奴隶
            
            if months_covered < 6:
                st.warning(f"🚩 **安全警示：** 你的防御力仅够支撑 {months_covered:.1f} 个月。")
                st.write("建议优先攒够 6 个月的备用金，这能让你在任何波动面前更有定力。")
            
            elif has_insurance == "尚未配置":
                st.info("💡 **防御缺口：** 你的财务底子不错，但侧翼缺乏防火墙。")
                st.write(f"> **智远提醒：** {COGNITION_BASE[1]}") # 引用第二条：保险原则
            
            else:
                st.success("🔥 **逻辑满分：** 财务底座非常稳健！")
                st.write(f"目前的你具备极佳的进取条件。{COGNITION_BASE[3]}") # 引用第四条：分享国运
            
            st.toast("逻辑校验完毕")

# 7. 底部口号
st.markdown("---")
st.markdown('<p class="footer-text">智远：自己的财，自己理。</p>', unsafe_allow_html=True)