import pandas as pd
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# Rule phân loại
rules = {
    'Email': ['Thiếu thông tin đầu vào'],
    'Search_DC': ['Tìm theo tên khách hàng và địa chỉ::'],
    'Search_SHD_DC': ['Tìm theo Số HĐ và TênKHG_DiaChi:'],
    'Phân công BOT': ['Tìm thấy kết quả:'],
}

# Tỷ lệ bot xử lý cho từng danh mục
percentages = {
    "Email": 0.20,
    "Search_DC": 0.35,
    "Search_SHD_DC": 0.45,
    "Phân công BOT": 0.60,
}

# Hàm chính
def classify_history_and_report(history_df: pd.DataFrame):
    categories = list(rules.keys())
    keywords = [" ".join(phrases) for phrases in rules.values()]

    df = history_df[["mail_id", "cmt", "timestamp"]].copy()
    df[list(rules.keys())] = np.nan

    for i, row in df.iterrows():
        text = str(row["cmt"])

        matched_category = None

        # Ưu tiên exact match với các cụm trong rules
        for cat, phrases in rules.items():
            for phrase in phrases:
                if phrase in text:
                    matched_category = cat
                    break
            if matched_category:
                break

        # Nếu không khớp exact → fallback dùng TF-IDF
        if not matched_category:
            vectorizer = TfidfVectorizer()
            tfidf_matrix = vectorizer.fit_transform(keywords + [text])
            similarities = cosine_similarity(tfidf_matrix[-1], tfidf_matrix[:-1])[0]
            best_match_idx = np.argmax(similarities)
            matched_category = categories[best_match_idx]

        df.at[i, matched_category] = 'x'

    # Thống kê & tính toán giữ nguyên như cũ
    actual_counts = {cat: df[cat].eq('x').sum() for cat in categories}
    total_cases = len(df)
    weighted_sum = sum(actual_counts.get(key, 0) * percentages.get(key, 0) for key in percentages.keys())
    final_ratio = weighted_sum / total_cases if total_cases > 0 else 0

    eval_data = {
        "Danh mục": [],
        "Số lượng": [],
        "Tỷ lệ bot xử lý": [],
        "Giá trị có trọng số": []
    }

    for key in percentages:
        eval_data["Danh mục"].append(key)
        eval_data["Số lượng"].append(actual_counts.get(key, 0))
        eval_data["Tỷ lệ bot xử lý"].append(f"{percentages[key]:.0%}")
        eval_data["Giá trị có trọng số"].append(actual_counts.get(key, 0) * percentages[key])

    eval_data["Danh mục"].append("Tổng số case")
    eval_data["Số lượng"].append(total_cases)
    eval_data["Tỷ lệ bot xử lý"].append("")
    eval_data["Giá trị có trọng số"].append("")

    eval_data["Danh mục"].append("Tỷ lệ cuối cùng")
    eval_data["Số lượng"].append("")
    eval_data["Tỷ lệ bot xử lý"].append(f"{final_ratio:.2%}")
    eval_data["Giá trị có trọng số"].append("")

    return df, pd.DataFrame(eval_data)