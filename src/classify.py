import pandas as pd
import re
import unicodedata

def normalize_lower(text):
    if not isinstance(text, str):
        return ""
    return text.lower().strip()

def preprocess_full(text):
    if not isinstance(text, str):
        return ""
    text = text.lower().strip()
    text = unicodedata.normalize('NFD', text)
    text = ''.join(c for c in text if unicodedata.category(c) != 'Mn')  # bỏ dấu
    text = re.sub(r'[^\w\s]', ' ', text)  # bỏ dấu câu
    text = re.sub(r'\s+', ' ', text)  # bỏ khoảng trắng thừa
    return text.strip()

def keyword_in_text(keyword, text):
    return re.search(rf'\b{re.escape(keyword)}\b', text) is not None

# Load file
def load_file(caseID):
    if "CA" in caseID:
        sheet = "CA"
    elif "AL" in caseID:
        sheet = "AL"
    else:
        raise ValueError("caseID không hợp lệ: phải chứa 'CA' hoặc 'AL'")

    df = pd.read_excel("Keyword.xlsx", sheet_name=sheet, engine="openpyxl")
    df = df.dropna(subset=["Keyword"])

    keyword_service_raw = {}
    keyword_service_clean = {}

    service_cols = df.columns[2:]  # Bỏ STT và Keyword

    for _, row in df.iterrows():
        keyword_raw = normalize_lower(row["Keyword"])
        keyword_clean = preprocess_full(row["Keyword"])

        for service in service_cols:
            if str(row[service]).strip().lower() == "x":
                keyword_service_raw.setdefault(keyword_raw, []).append(service)
                keyword_service_clean.setdefault(keyword_clean, []).append(service)

    return keyword_service_raw, keyword_service_clean

def classify_service(title, content, caseID):
    keyword_service_raw, keyword_service_clean = load_file(caseID)

    title_raw = normalize_lower(title)
    content_raw = normalize_lower(content)

    # Dò theo dấu câu
    for keyword, services in keyword_service_raw.items():
        if not keyword:
            continue
        if keyword_in_text(keyword, title_raw):
            return {"caseID": caseID, "matched_keyword": keyword, "matched_service": services[0], "source": "title (raw)"}
    for keyword, services in keyword_service_raw.items():
        if not keyword:
            continue
        if keyword_in_text(keyword, content_raw):
            return {"caseID": caseID, "matched_keyword": keyword, "matched_service": services[0], "source": "content (raw)"}

    # 2. Chuẩn hóa bỏ dấu để dò lại
    title_clean = preprocess_full(title)
    content_clean = preprocess_full(content)

    for keyword, services in keyword_service_clean.items():
        if not keyword:
            continue
        if keyword_in_text(keyword, title_clean):
            return {"caseID": caseID, "matched_keyword": keyword, "matched_service": services[0], "source": "title (cleaned)"}
    for keyword, services in keyword_service_clean.items():
        if not keyword:
            continue
        if keyword_in_text(keyword, content_clean):
            return {"caseID": caseID, "matched_keyword": keyword, "matched_service": services[0], "source": "content (cleaned)"}

    return {"caseID": caseID, "matched_keyword": None, "matched_service": "Không xác định", "source": None}

# Test
# if __name__ == "__main__":
#     caseID = "CA202504250285"
#     input_title = "Vietinbank Đông Anh - Kênh truyền FPT tại phòng giao dịch Đồng Dầu"
#     input_content = """
#     Kênh truyền FPT tại phòng giao dịch Đồng Dầu - Vietibank Đông Anh, PGD Đồng Dầu: Thôn Đồng Dầu, xã Dục Tú, huyện Đông Anh, TP. Hà Nội. ĐT (P*PGDDongDau*90phoDuNoi,MaiLam,DongAnh*MN*FPT*) mất tín hiệu.
#     Đầu mối phối hợp tại Vietinbank Đông Anh: 
#     Đề nghị FPT hỗ trợ.
#     Trân trọng./.
#     Trần Đức 
#     ĐIỆN TOÁN | PHÒNG DVKH | VIETINBANK CHI NHÁNH ĐÔNG ANH
#     """

#     result = classify_service(input_title, input_content, caseID)
#     print("Keyword khớp:", result["matched_keyword"])
#     print("Dịch vụ xác định:", result["matched_service"])
#     print("Nguồn:", result["source"])
