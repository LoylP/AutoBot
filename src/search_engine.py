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

def search_bm25(so_hop_dong='', ma_trien_khai='', loai_dv='', ten_khach_hang='', dia_chi_hd='', top_k=10):
    filtered_df = df.copy()
    
    if loai_dv:
        filtered_df = filtered_df[filtered_df['Loại dịch vụ'].astype(str) == loai_dv]
    
    so_hop_dong = clean_text(so_hop_dong)
    ma_trien_khai = clean_text(ma_trien_khai)
    ten_khach_hang = clean_text(ten_khach_hang)
    dia_chi_hd = clean_text(dia_chi_hd)
    print("input: ", so_hop_dong, ten_khach_hang, dia_chi_hd)

    exact_match = filtered_df[(filtered_df['Mã Triển Khai'].astype(str) == so_hop_dong) | 
                              (filtered_df['Số HĐ'].astype(str) == so_hop_dong)]
    
    if exact_match.empty and ma_trien_khai:
        exact_match = filtered_df[(filtered_df['Mã Triển Khai'].astype(str) == ma_trien_khai) | 
                                  (filtered_df['Số HĐ'].astype(str) == ma_trien_khai)]
    
    if not exact_match.empty:
        return exact_match.to_dict(orient='records')
    
    if not ten_khach_hang and not dia_chi_hd:
        return exact_match.to_dict(orient='records')

    query_text = f"{ten_khach_hang} {dia_chi_hd}".strip()
    
    bm25_corpus = [f"{khach} {dc}".split() for khach, dc in zip(filtered_df['Tên KHG'], filtered_df['Địa chỉ triển khai'])]
    bm25_model = BM25Okapi(bm25_corpus)
    
    scores = bm25_model.get_scores(query_text.split())
    top_indices = np.argsort(scores)[::-1][:top_k]
    
    results = [
        {
            "STT": filtered_df.iloc[i]['STT'],
            "Số HĐ": filtered_df.iloc[i]['Số HĐ'],
            "Mã Triển Khai": filtered_df.iloc[i]['Mã Triển Khai'],
            "Loại dịch vụ": filtered_df.iloc[i]['Loại dịch vụ'],
            "Tên KHG": filtered_df.iloc[i]['Tên KHG'],
            "Địa chỉ triển khai": filtered_df.iloc[i]['Địa chỉ triển khai'],
            "score_bm25": scores[i],
        }
        for i in top_indices
    ]
    
    return results

def rerank_with_tfidf(results, ten_khach_hang='', dia_chi_hd=''):
    query_text = f"{clean_text(ten_khach_hang)} {clean_text(dia_chi_hd)}".strip()
    
    if not query_text or not results:
        return results
    
    documents = [query_text] + [f"{clean_text(res['Tên KHG'])} {clean_text(res['Địa chỉ triển khai'])}" for res in results]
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
