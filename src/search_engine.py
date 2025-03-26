import pandas as pd
import numpy as np
from sqlalchemy import create_engine
from rank_bm25 import BM25Okapi
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import re

# Kết nối database
engine = create_engine('sqlite:///ihub_database.db')

def clean_text(text):
    return re.sub(r"[^\w\s]", "", text).strip() if isinstance(text, str) else ""

def load_data_from_db():
    df = pd.read_sql_table('dskh_table', con=engine).fillna('')
    return df

df = load_data_from_db()

def search_bm25(so_hop_dong='', ma_trien_khai='', loai_dv='', top_k=10):
    filtered_df = df.copy()
    
    if loai_dv:
        filtered_df = filtered_df[filtered_df['Loại dịch vụ'].astype(str) == loai_dv]

    so_hop_dong = clean_text(so_hop_dong)
    ma_trien_khai = clean_text(ma_trien_khai)

    results = []

    if so_hop_dong and ma_trien_khai:
        match_shd = filtered_df[filtered_df['Số HĐ'].astype(str) == so_hop_dong]
        match_mtk = filtered_df[filtered_df['Mã Triển Khai'].astype(str) == ma_trien_khai]
        match_shd_cross = filtered_df[filtered_df['Số HĐ'].astype(str) == ma_trien_khai]
        match_mtk_cross = filtered_df[filtered_df['Mã Triển Khai'].astype(str) == so_hop_dong]

        candidates = [
            match_shd,
            match_mtk,
            match_shd_cross,
            match_mtk_cross
        ]

        # Lọc các DataFrame không rỗng
        non_empty_candidates = [df_ for df_ in candidates if not df_.empty]

        if non_empty_candidates:
            # Chọn DataFrame có số dòng ít nhất
            results = min(non_empty_candidates, key=len)
        else:
            results = pd.DataFrame()

    elif so_hop_dong:
        match_in_sohd = filtered_df[filtered_df['Số HĐ'].astype(str) == so_hop_dong]
        match_in_mtk = filtered_df[filtered_df['Mã Triển Khai'].astype(str) == so_hop_dong]

        if not match_in_sohd.empty and not match_in_mtk.empty:
            results = match_in_sohd if len(match_in_sohd) <= len(match_in_mtk) else match_in_mtk
        elif not match_in_sohd.empty:
            results = match_in_sohd
        elif not match_in_mtk.empty:
            results = match_in_mtk
        else:
            results = pd.DataFrame()

    elif ma_trien_khai:
        match_mtk = filtered_df[filtered_df['Mã Triển Khai'].astype(str) == ma_trien_khai]
        results = match_mtk if not match_mtk.empty else pd.DataFrame()
    else:
        results = pd.DataFrame()

    return results.to_dict(orient='records')

def rerank_with_tfidf(results, ten_khach_hang='', dia_chi_hd=''):
    query_text = f"{clean_text(ten_khach_hang)} {clean_text(dia_chi_hd)}".strip()
    
    if not query_text:
        return results

    # Nếu results rỗng → rerank toàn bộ df
    if not results:
        results = df.copy().to_dict(orient='records')

    documents = [query_text] + [
        f"{clean_text(res['Tên KHG'])} {clean_text(res['Địa chỉ triển khai'])}"
        for res in results
    ]

    vectorizer = TfidfVectorizer()
    tfidf_matrix = vectorizer.fit_transform(documents)

    cosine_scores = cosine_similarity(tfidf_matrix[0:1], tfidf_matrix[1:]).flatten()

    for i, res in enumerate(results):
        res["score_tfidf"] = cosine_scores[i]

    sorted_results = sorted(results, key=lambda x: x["score_tfidf"], reverse=True)
    return sorted_results[:5]

# if __name__ == "__main__":
#     bm25_results = search_bm25(so_hop_dong="SGIDA0165", dia_chi_hd="Phu minh Soc Son Hà Nội")
#     final_results = rerank_with_tfidf(bm25_results, dia_chi_hd="Phu minh Soc Son Hà Nội")
    
#     print("Final ranked results:", final_results)
