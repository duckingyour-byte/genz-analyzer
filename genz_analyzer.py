import streamlit as st

# قاموس قيات ومصطلحات الكوميونيتي المحدث بأسلوبك الفخم (نسخة معقمة للدكتور)
GENZ_DICTIONARY = {
    "ate": "يعني لهطتي الجو ومسحتي الساحة يالملكة وربي 🔥👑",
    "boots": "حرفياً؟؟؟ أو ح ر ف ي ا 💅",
    "cooked": "يعني حتاكلين خره / وضعه منتهي 💀",
    "sus": "يعني تصرفات فلوبه 🤡",
    "slay": "يعني أكلتي الجو يالملكة أنتي وفجرتي المكان 💅🔥",
    "sis": "يعني أخت وعضوة من ضمن الكوميونيتي يعمري 🏳️‍🌈✨",
    "werk": "يعني اكليهمممم؟؟؟ استمري بالقصف والجمال 💃🔥",
    "chop": "يعني إقصاء وتفشيل / مظهرها أو كلامها فلوب ويفشل ✂️💀",
    "a mess": "يعني الوضع مهزلة، فوضى، والمنظر يضحك ويفشل فلوبه..."
}


def analyze_sentiment(text):
    text_lower = text.lower()
    positive_words = ["slay", "ate", "werk", "sis", "🔥", "👑", "💅"]
    negative_words = ["cooked", "sus", "chop", "a mess", "💀", "🤡", "❌"]

    pos_count = sum(1 for word in positive_words if word in text_lower)
    neg_count = sum(1 for word in negative_words if word in text_lower)

    if pos_count > neg_count:
        return "إيجابي ولهط الساحة (Ate & Slayed) 👑💅"
    elif neg_count > pos_count:
        return "وضعه منتهي وحياكل خره (Cooked & A Mess) 💀"
    else:
        return "وضع هادئ وسكته (Neutral) 😐"


# 🌐 تصميم واجهة الموقع
st.set_page_config(page_title="Stan Twitter Analyzer", page_icon="💅", layout="centered")

st.title("💅 Stan Twitter & Gen-Z Analyzer")
st.subheader("محلل القيات ومصطلحات الكوميونيتي والسوشال ميديا")
st.write("أدخل المنشور أو القصف لتحليله وفك شفراته وفهم المشاعر فوراً بأسلوب الكوميونيتي.")

# صندوق إدخال النص
user_input = st.text_area("✍️ ضع اللهط أو البوست هنا:",
                          placeholder="مثال: She wore that dress? honey it's a mess and a total chop boots!")

# زر التحليل
if st.button("📊 بدء التحليل الفوري"):
    if user_input.strip() == "":
        st.warning("⚠️ يمعود اكتب شي أولاً عاد نخليه يلهط بالتحليل!")
    else:
        st.divider()
        st.subheader("📊 [نتائج تفكيك الشفرة]:")

        # 1. تحليل المشاعر
        sentiment_result = analyze_sentiment(user_input)
        st.metric(label="🔹 حالة ونبرة النص العامة:", value=sentiment_result)

        # 2. فحص المصطلحات
        found_slangs = []
        for slang, meaning in GENZ_DICTIONARY.items():
            if slang in user_input.lower():
                found_slangs.append((slang, meaning))

        if found_slangs:
            st.write("### 🔹 الكلمات المكتشفة من الكوميونيتي:")
            for slang, meaning in found_slangs:
                st.info(f"**[{slang}]** ➡️ {meaning}")
        else:
            st.info("🔹 البوست عادي وما بيه أي لهط أو قصف مالت ملكات.")

        st.success("✅ تم التحليل واكلناهمممم! 🏁")