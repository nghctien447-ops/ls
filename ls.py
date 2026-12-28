import streamlit as st
import random

st.set_page_config(page_title="Lịch sử - Quiz Game", page_icon="🎯", layout="centered")

st.markdown("""
<style>
.stApp {background: #000000;}
h1 {color:#6938ef;text-align:center;}
div.stButton > button {width:100%; min-height:54px; border-radius:13px;
font-weight:600; border:0;}
</style>
""", unsafe_allow_html=True)

# Bộ câu hỏi được lấy từ tài liệu bạn gửi (50 câu trắc nghiệm).
QUESTIONS = [
    {
        "question": "Phát minh ra chữ số tự nhiên và số 0 là thành tựu nổi bật của nền văn minh nào sau đây?",
        "answers": [
            "Ai Cập.",
            "Ấn Độ.",
            "Trung Quốc.",
            "Lưỡng Hà."
        ]
    },
    {
        "question": "“Tính được căn bậc 2 và bậc 3, tính được diện tích các hình tiêu biểu” là thành tựu tiêu biểu của văn minh Ấn Độ trên lĩnh vực nào sau đây?",
        "answers": [
            "Kiến trúc.",
            "Điêu khắc.",
            "Y học.",
            "Toán học."
        ]
    },
    {
        "question": "Ấn Độ là quê hương của những tôn giáo lớn nào sau đây?",
        "answers": [
            "Phật giáo, Đạo giáo.",
            "Phật giáo, Hin-đu giáo.",
            "Thiên Chúa giáo, Hồi giáo.",
            "Phật giáo, Hồi giáo."
        ]
    },
    {
        "question": "Văn hoá truyền thống Ấn Độ có ảnh hưởng rõ nét nhất ở khu vực nào sau đây?",
        "answers": [
            "Đông Bắc Á.",
            "Trung Đông.",
            "Đông Nam Á.",
            "Tây Á."
        ]
    },
    {
        "question": "Lĩnh vực nào sau đây của nền văn minh Ấn Độ thời kì cổ - trung đại có ảnh hưởng lớn đến Việt Nam?",
        "answers": [
            "Mianma.",
            "Ấn Độ.",
            "Anh.",
            "Pháp."
        ]
    },
    {
        "question": "Sự hình thành và phát triển của nền văn minh Trung Hoa thời cổ - trung đại gắn liền với con sông nào sau đây?",
        "answers": [
            "Sông Ấn.",
            "Sông Hoàng Hà.",
            "Sông Nin.",
            "Sông Hằng."
        ]
    },
    {
        "question": "Một trong những chữ viết cổ do người Trung Quốc sáng tạo ra là",
        "answers": [
            "chữ Nôm.",
            "chữ Phạn.",
            "chữ Kim văn.",
            "chữ La-tinh."
        ]
    },
    {
        "question": "Chữ tượng hình của người Trung Hoa khắc trên mai rùa, xương thú được gọi là",
        "answers": [
            "Chữ Tiểu triện.",
            "Chữ Đại triện.",
            "Chữ Lệ thư.",
            "Chữ Giáp cốt."
        ]
    },
    {
        "question": "Chữ viết của văn minh Trung Quốc ảnh hưởng sâu sắc đến chữ viết của quốc gia nào sau đây?",
        "answers": [
            "Ấn Độ.",
            "Ai Cập.",
            "Việt Nam.",
            "Hy Lạp."
        ]
    },
    {
        "question": "Lý Bạch, Đỗ Phủ, Bạch Cư Dị là những tác giả văn học nổi tiếng của văn minh Trung Hoa với thể loại nào sau đây?",
        "answers": [
            "Tiểu thuyết.",
            "Thơ Đường.",
            "Truyện ngắn.",
            "Phóng sự."
        ]
    },
    {
        "question": "“Tứ đại danh tác” của nền văn học Trung Quốc thời Minh, Thanh là",
        "answers": [
            "Tây du ký, Thuỷ hử, Hồng lâu mộng, Liêu trai chí dị.",
            "Tây du ký, Thuỷ hử, Đông Chu liệt quốc, Tam quốc diễn nghĩa.",
            "Tây du ký, Kim Vân Kiều, Hồng lâu mộng, Tam quốc diễn nghĩa.",
            "Tây du ký, Thuỷ hử, Hồng lâu mộng, Tam quốc diễn nghĩa."
        ]
    },
    {
        "question": "Tác phẩm văn học nào sau đây của Trung Quốc là một bộ tổng hợp thơ ca dân gian, đồng thời là một trong năm bộ kinh điển của Nho giáo?",
        "answers": [
            "Tây du ký.",
            "Hồng lâu mộng.",
            "Kinh Thi.",
            "Thủy hử."
        ]
    },
    {
        "question": "Học thuyết nào sau đây đã trở thành hệ tư tưởng chính thống của chế độ quân chủ chuyên chế ở Trung Quốc?",
        "answers": [
            "Đạo giáo.",
            "Phật giáo.",
            "Nho giáo.",
            "Hồi giáo."
        ]
    },
    {
        "question": "“Sử dụng hệ số đếm thập phân, tính được diện tích các hình phẳng” là thành tựu của văn minh Trung Hoa trên lĩnh vực nào sau đây?",
        "answers": [
            "Kiến trúc.",
            "Điêu khắc.",
            "Toán học.",
            "Y học."
        ]
    },
    {
        "question": "Một trong những phát minh lớn về kĩ thuật của người Trung Hoa thời cổ đại là",
        "answers": [
            "máy tính điện tử.",
            "kĩ thuật in.",
            "động cơ hơi nước.",
            "động cơ điện."
        ]
    },
    {
        "question": "Những quốc gia nào sau đây gắn liền với nền văn minh cổ đại phương Tây?",
        "answers": [
            "Trung Quốc.",
            "Hy Lạp - La Mã.",
            "Ấn Độ.",
            "Ai Cập."
        ]
    },
    {
        "question": "Những định lí, định đề đầu tiên có giá trị khái quát cao của toán học ra đời ở",
        "answers": [
            "Rô-ma.",
            "Hy Lạp.",
            "Trung Quốc.",
            "Ấn Độ."
        ]
    },
    {
        "question": "Nền văn học phương Tây được hình thành trên cơ sở",
        "answers": [
            "văn học cổ của Hy Lạp và La Mã.",
            "văn học trung đại của Hy Lạp và La Mã.",
            "văn học cổ của người Trung Quốc.",
            "văn học cổ của người phương Tây."
        ]
    },
    {
        "question": "Hệ chữ cái La-tinh và hệ chữ số La Mã là thành tựu của cư dân cổ",
        "answers": [
            "Ấn Độ.",
            "Lưỡng Hà.",
            "Trung Quốc.",
            "Hy Lạp – La Mã."
        ]
    },
    {
        "question": "Nền văn học cổ đại Hy Lạp – La Mã được tạo nguồn cảm hứng và đề tài phong phú từ",
        "answers": [
            "thần thoại.",
            "truyện cười.",
            "truyện ngắn.",
            "tiểu thuyết."
        ]
    },
    {
        "question": "Về nghệ thuật, người Hy Lạp – La Mã cổ đại đã đạt được những thành tựu rực rỡ nào dưới đây?",
        "answers": [
            "Xây chùa.",
            "Kiến trúc.",
            "Sân khấu.",
            "Dân gian."
        ]
    },
    {
        "question": "Về nghệ thuật, người Hy Lạp – La Mã cổ đại đã đạt được những thành tựu rực rỡ nào dưới đây?",
        "answers": [
            "Xây chùa.",
            "Điêu khắc.",
            "Sân khấu.",
            "Dân gian."
        ]
    },
    {
        "question": "Về nghệ thuật, người Hy Lạp – La Mã cổ đại đã đạt được những thành tựu rực rỡ nào dưới đây?",
        "answers": [
            "Xây chùa.",
            "Hội họa.",
            "Sân khấu.",
            "Dân gian."
        ]
    },
    {
        "question": "Đền Pác-tê-nông là thành tựu của người Hy Lạp – La Mã cổ đại trên lĩnh vực",
        "answers": [
            "kiến trúc.",
            "điêu khắc.",
            "hội họa.",
            "xây dựng."
        ]
    },
    {
        "question": "Đền thờ thần Dớt là thành tựu của người Hy Lạp – La Mã cổ đại trên lĩnh vực",
        "answers": [
            "kiến trúc.",
            "điêu khắc.",
            "hội họa.",
            "xây dựng."
        ]
    },
    {
        "question": "Đấu trường Cô-li-dê là thành tựu của người Hy Lạp – La Mã cổ đại trên lĩnh vực",
        "answers": [
            "kiến trúc.",
            "điêu khắc.",
            "hội họa.",
            "xây dựng."
        ]
    },
    {
        "question": "Cách tính lịch 1 năm có 365 ngày và 1/4 ngày là thành quả của cư dân",
        "answers": [
            "Hy Lạp.",
            "La Mã.",
            "Ai Cập.",
            "Trung Quốc."
        ]
    },
    {
        "question": "Tôn giáo cổ xưa và được coi là chính thống giáo của người Hy Lạp - La Mã cổ đại là",
        "answers": [
            "Phật giáo.",
            "Nho giáo.",
            "Cơ Đốc giáo.",
            "Hin-đu giáo."
        ]
    },
    {
        "question": "Năm 776 TCN, tại đền thờ thần Dớt ở Ô-lim-pi-a (Hy Lạp) đã diễn ra sự kiện nào sau đây?",
        "answers": [
            "Chính quyền La Mã chính thức công nhận Cơ Đốc giáo.",
            "Các cuộc đấu tranh của nô lệ và dân nghèo bùng nổ.",
            "Đại hội thể thao Pa-na-thê-nai-a tại A-ten.",
            "Đại hội Ô-lim-píc đầu tiên được tổ chức."
        ]
    },
    {
        "question": "Nội dung nào sau đây không phản ánh đúng đặc điểm về tôn giáo của người Hy Lạp - La Mã cổ đại?",
        "answers": [
            "Tín ngưỡng thờ đa thần.",
            "Thường xuyên hiến tế.",
            "Chỉ thờ độc tôn một vị thần.",
            "Cầu nguyện và tổ chức lễ hội."
        ]
    },
    {
        "question": "Cuộc cách mạng công nghiệp lần thứ nhất diễn ra vào giữa thế kỉ XVIII, khởi đầu ở nước",
        "answers": [
            "Anh.",
            "Mỹ.",
            "Đức.",
            "Pháp."
        ]
    },
    {
        "question": "Một trong những thành tựu tiêu biểu của cuộc cách mạng công nghiệp lần thứ nhất là việc phát minh ra",
        "answers": [
            "máy bay.",
            "ô tô.",
            "máy hơi nước.",
            "máy tính."
        ]
    },
    {
        "question": "Cuối thế kỉ XVIII, phát minh nào sau đây đã khởi đầu quá trình công nghiệp hóa ở nước Anh?",
        "answers": [
            "Máy tính điện tử.",
            "Trí tuệ nhân tạo.",
            "Máy hơi nước.",
            "Động cơ điện."
        ]
    },
    {
        "question": "Nội dung nào sau đây phản ánh thành tựu của cuộc cách mạng công nghiệp lần thứ nhất trong lĩnh vực giao thông vận tải?",
        "answers": [
            "Xuất hiện lò luyện quặng theo phương pháp mới.",
            "Sự ra đời và hoàn thiện của động cơ đốt trong.",
            "Sự phát triển mạnh của ô tô và ngành hàng không.",
            "Sự xuất hiện của tàu thủy chạy bằng hơi nước."
        ]
    },
    {
        "question": "Sự ra đời của máy hơi nước cuối thế kỉ XVIII gắn liền với công lao to lớn của",
        "answers": [
            "Giêm Oát.",
            "Giôn Ba-bơ.",
            "Xti-phen-xơn.",
            "Các-ben."
        ]
    },
    {
        "question": "Nội dung nào sau đây phản ánh thành tựu của cuộc cách mạng công nghiệp lần thứ nhất trong lĩnh vực luyện kim?",
        "answers": [
            "Xuất hiện lò luyện quặng theo phương pháp mới.",
            "Sự ra đời và hoàn thiện của động cơ hơi nước.",
            "Sự phát triển mạnh của ô tô và ngành hàng không.",
            "Sự xuất hiện của chiếc đầu máy xe lửa đầu tiên."
        ]
    },
    {
        "question": "Trong cuộc cách mạng công nghiệp lần thứ nhất, Rô-bớt Phơn-tơn đã chế tạo thành công",
        "answers": [
            "máy tính điện tử.",
            "tàu thủy chạy bằng hơi nước.",
            "hệ thống máy tự động.",
            "động cơ điện xoay chiều."
        ]
    },
    {
        "question": "Cách mạng công nghiệp lần thứ nhất diễn ra vào khoảng thời gian nào?",
        "answers": [
            "Cuối thế kỉ XVI.",
            "Đầu thế kỉ XIX.",
            "Nửa sau thế kỉ XIX.",
            "Nửa sau thế kỉ XVIII."
        ]
    },
    {
        "question": "Cuộc cách mạng công nghiệp lần thứ hai đã sử dụng rộng rãi nhiều nguồn năng lượng vào sản xuất công nghiệp, ngoại trừ",
        "answers": [
            "than đá.",
            "điện.",
            "hạt nhân.",
            "dầu mỏ."
        ]
    },
    {
        "question": "Một trong những thành tựu tiêu biểu của cuộc cách mạng công nghiệp lần thứ hai là việc phát minh ra",
        "answers": [
            "điện thoại.",
            "thiết bị điện tử.",
            "máy hơi nước.",
            "máy tính."
        ]
    },
    {
        "question": "Nội dung nào sau đây phản ánh thành tựu của cuộc cách mạng công nghiệp lần thứ hai trong lĩnh vực giao thông vận tải?",
        "answers": [
            "Xuất hiện lò luyện quặng theo phương pháp mới.",
            "Sự ra đời và hoàn thiện của sản xuất dây chuyền.",
            "Sự phát triển mạnh của ô tô và ngành hàng không.",
            "Sự xuất hiện của tàu thủy chạy bằng hơi nước."
        ]
    },
    {
        "question": "Trong cuộc cách mạng công nghiệp lần thứ hai, Tô-mát Ê-đi-xơn đã phát minh ra",
        "answers": [
            "bóng đèn điện.",
            "động cơ hơi nước.",
            "máy tính điện tử.",
            "linh kiện bán dẫn."
        ]
    },
    {
        "question": "Trong cuộc cách mạng công nghiệp lần thứ hai, phát minh nào sau đây đã đánh dấu sự ra đời của ngành hàng không thế giới?",
        "answers": [
            "Ô tô.",
            "Động cơ điện.",
            "Máy điện tín.",
            "Máy bay."
        ]
    },
    {
        "question": "Trong cuộc cách mạng công nghiệp lần thứ hai, phát minh nào sau đây giúp cho việc liên lạc ngày càng trở nên thuận tiện hơn?",
        "answers": [
            "Động cơ đốt trong.",
            "Động cơ điện.",
            "Máy điện tín.",
            "Máy hơi nước."
        ]
    },
    {
        "question": "Ở thế kỉ XVIII, những tiến bộ về kĩ thuật ở Anh chủ yếu diễn ra trong các ngành nào?",
        "answers": [
            "Dệt, luyện kim và phát minh máy móc.",
            "Ngành luyện kim, khai thác mỏ và dệt.",
            "Dệt, luyện kim và giao thông vận tải.",
            "Khai thác mỏ, dệt và giao thông vận tải."
        ]
    },
    {
        "question": "Thành tựu khoa học và kĩ thuật quan trọng nhất của cuộc Cách mạng công nghiệp lần thứ hai từ giữa thế kỉ XIX đến đầu thế kỉ XX là",
        "answers": [
            "máy hơi nước và điện.",
            "động cơ đốt trong và ô tô.",
            "máy hơi nước và điện thoại.",
            "điện và động cơ đốt trong."
        ]
    },
    {
        "question": "Giữa thế kỉ XIX đến đầu thế kỉ XX là khoảng thời gian diễn ra cuộc cách mạng nào sau đây?",
        "answers": [
            "Cách mạng công nghiệp lần thứ nhất.",
            "Cách mạng công nghiệp lần thứ hai.",
            "Cách mạng công nghiệp lần thứ ba.",
            "Cách mạng công nghiệp lần thứ tư."
        ]
    },
    {
        "question": "“Ông vua xe hơi” nước Mỹ là ai?",
        "answers": [
            "Tô-mát Ê-đi-xơn.",
            "Hen-ri Pho.",
            "Can Ben.",
            "Hen-ri Bê-sê-mơ."
        ]
    },
    {
        "question": "Vì sao Anh là quốc gia đi tiên phong trong cuộc cách mạng công nghiệp cuối thế kỷ XVIII đầu thế kỷ XIX?",
        "answers": [
            "Nước Anh sớm hội tụ đầy đủ các điều kiện.",
            "Cuối thế kỷ XVIII Anh có nhiều thuộc địa.",
            "Văn hóa Phục hưng nổ ra đầu tiên ở Anh.",
            "Nhận được sự ủng hộ của Giáo hội Kitô."
        ]
    },
    {
        "question": "Một trong những nội dung là đặc trưng của cuộc cách mạng công nghiệp lần thứ nhất là",
        "answers": [
            "quá trình xâm lược thuộc địa.",
            "cơ giới hóa sản xuất nông nghiệp.",
            "sự tiến bộ về khoa học, kỹ thuật.",
            "máy hơi nước và cơ giới hóa sản xuất."
        ]
    }
]

# Đáp án tham khảo được gán theo nội dung kiến thức.
# Lưu ý: Câu 5 và câu 28 trong tài liệu có phương án chưa khớp hoàn toàn với câu hỏi.
ANSWER_KEYS = ["B", "D", "B", "C", "B", "B", "C", "D", "C", "B", "D", "C", "C", "C", "B", "B", "B", "A", "D", "A", "B", "B", "B", "A", "A", "A", "C", "C", "D", "C", "A", "C", "C", "D", "A", "A", "B", "D", "C", "A", "C", "A", "D", "C", "A", "D", "B", "B", "A", "D"]
LETTERS = ["A", "B", "C", "D"]

def start_game():
    order = list(range(len(QUESTIONS)))
    random.shuffle(order)
    st.session_state.order = order
    st.session_state.index = 0
    st.session_state.score = 0
    st.session_state.answered = False
    st.session_state.started = True
    st.session_state.finished = False
    st.session_state.player_answers = {}

st.title("🎯 LỊCH SỬ QUIZ GAME")
st.caption("Ôn tập: Văn minh cổ - trung đại và các cuộc cách mạng công nghiệp")

if "started" not in st.session_state:
    st.session_state.started = False
if "finished" not in st.session_state:
    st.session_state.finished = False

if not st.session_state.started:
    st.write("### Chào mừng bạn đến với thử thách!")
    name = st.text_input("Tên người chơi")
    st.info(f"Bộ đề gồm {len(QUESTIONS)} câu hỏi. Mỗi lượt chơi sẽ xáo trộn câu hỏi và đáp án.")
    if st.button("🚀 BẮT ĐẦU", use_container_width=True):
        if name.strip():
            st.session_state.name = name.strip()
            start_game()
            st.rerun()
        else:
            st.warning("Bạn hãy nhập tên trước khi bắt đầu.")

elif not st.session_state.finished:
    idx = st.session_state.index
    qnum = st.session_state.order[idx]
    q = QUESTIONS[qnum]
    correct_letter = ANSWER_KEYS[qnum]
    correct_answer = q["answers"][LETTERS.index(correct_letter)]

    st.write(f"👤 Người chơi: **{st.session_state.name}**")
    st.progress((idx + 1) / len(QUESTIONS))
    st.caption(f"Câu {idx + 1} / {len(QUESTIONS)}")
    st.markdown(
        f"<div style='background:#6938ef;color:white;padding:22px;"
        f"border-radius:16px;font-size:21px;font-weight:700'>{q['question']}</div>",
        unsafe_allow_html=True
    )
    st.write("")
    if not st.session_state.answered:
        shuffled = st.session_state.get("display_answers")
        if st.session_state.get("display_for") != qnum:
            shuffled = list(enumerate(q["answers"]))
            random.shuffle(shuffled)
            st.session_state.display_answers = shuffled
            st.session_state.display_for = qnum
        colors = ["🟥", "🟦", "🟨", "🟩"]
        for pos, (original_index, answer) in enumerate(shuffled):
            if st.button(f"{colors[pos]}  {answer}", key=f"q{qnum}_a{pos}", use_container_width=True):
                chosen_letter = LETTERS[original_index]
                st.session_state.player_answers[qnum] = chosen_letter
                st.session_state.answered = True
                if chosen_letter == correct_letter:
                    st.session_state.score += 1
                st.rerun()
    else:
        chosen = st.session_state.player_answers[qnum]
        if chosen == correct_letter:
            st.success("🎉 Chính xác!")
        else:
            st.error("❌ Chưa chính xác!")
        st.write(f"Đáp án đúng: **{correct_letter}. {correct_answer}**")
        if st.button("➡️ CÂU TIẾP THEO", use_container_width=True):
            st.session_state.index += 1
            st.session_state.answered = False
            st.session_state.pop("display_for", None)
            if st.session_state.index >= len(QUESTIONS):
                st.session_state.finished = True
            st.rerun()

else:
    total = len(QUESTIONS)
    score = st.session_state.score
    st.balloons()
    st.subheader(f"🏆 Hoàn thành, {st.session_state.name}!")
    st.metric("Số câu đúng", f"{score} / {total}")
    st.progress(score / total)
    st.write(f"Tỉ lệ chính xác: **{score / total:.0%}**")
    with st.expander("Xem lại đáp án"):
        for qnum in st.session_state.order:
            q = QUESTIONS[qnum]
            right = ANSWER_KEYS[qnum]
            chosen = st.session_state.player_answers.get(qnum, "Chưa trả lời")
            mark = "✅" if chosen == right else "❌"
            st.write(f"{mark} Câu {qnum + 1} — Bạn chọn: {chosen} | Đáp án: {right}")
    if st.button("🔄 CHƠI LẠI", use_container_width=True):
        st.session_state.started = False
        st.session_state.finished = False
        st.rerun()
