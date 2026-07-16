
import streamlit as st

st.set_page_config(
    page_title="银行客户沟通话术生成器",
    page_icon="🏦",
    layout="wide"
)

st.title("🏦 银行客户沟通话术生成器")

st.markdown("输入客户信息，AI 自动生成专业沟通话术。")

left,right = st.columns([1,2])

with left:

    customer = st.selectbox(
        "客户类型",
        [
            "新客户",
            "老客户",
            "高净值客户",
            "企业主",
            "年轻客户"
        ]
    )

    channel = st.selectbox(
        "沟通渠道",
        [
            "微信",
            "电话",
            "面谈",
            "短信"
        ]
    )

    business = st.selectbox(
        "业务类型",
        [
            "存款",
            "基金",
            "理财",
            "贷款",
            "信用卡"
        ]
    )

    scenario = st.text_area(
        "客户情况",
        placeholder="例如：客户觉得基金收益不好，最近市场不好，不想投资。"
    )

    if st.button("✨ 生成话术",use_container_width=True):

        st.session_state["generate"] = True

with right:

    st.subheader("AI生成结果")

    if "generate" in st.session_state:

        st.success("这里以后就是GPT返回的话术。")

        st.markdown("### 开场白")

        st.info("您好，我是XX银行客户经理，很高兴为您服务。")

        st.markdown("### 异议处理")

        st.info("理解您的顾虑，目前很多客户都有类似想法。")

        st.markdown("### 促成")

        st.info("如果方便的话，我们可以预约一个时间详细沟通。")
