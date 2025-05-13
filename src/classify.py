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
    return re.search(rf'\b{re.escape(keyword)}\w*\d*\b', text, re.IGNORECASE) is not None

def extract_full_shd(keyword, text):
    match = re.search(rf'\b({re.escape(keyword)}\w*\d+)\b', text, re.IGNORECASE)
    if match:
        return match.group(1).upper()
    return ""

def load_file(caseID):
    if "CA" in caseID:
        sheet = "CA"
    elif "AL" in caseID:
        sheet = "AL"
    else:
        raise ValueError("caseID không hợp lệ: phải chứa 'CA' hoặc 'AL'")

    df_service = pd.read_excel("Keyword.xlsx", sheet_name=sheet, engine="openpyxl").dropna(subset=["Keyword"])
    df_shd = pd.read_excel("Keyword.xlsx", sheet_name="SHD", engine="openpyxl").dropna(subset=["Keyword"])

    keyword_service_raw = {}
    keyword_service_clean = {}
    keyword_shd = [normalize_lower(k) for k in df_shd["Keyword"].tolist()]

    service_cols = df_service.columns[2:]  # Bỏ STT và Keyword

    for _, row in df_service.iterrows():
        keyword_raw = normalize_lower(row["Keyword"])
        keyword_clean = preprocess_full(row["Keyword"])
        for service in service_cols:
            if str(row[service]).strip().lower() == "x":
                keyword_service_raw.setdefault(keyword_raw, []).append(service)
                keyword_service_clean.setdefault(keyword_clean, []).append(service)

    return keyword_service_raw, keyword_service_clean, keyword_shd

def classify_service(title, content, caseID):
    keyword_service_raw, keyword_service_clean, keyword_shd = load_file(caseID)

    title_raw = normalize_lower(title)
    content_raw = normalize_lower(content)
    title_clean = preprocess_full(title)
    content_clean = preprocess_full(content)

    full_text_raw = title_raw + " " + content_raw
    full_text_clean = title_clean + " " + content_clean

    # Dò số hợp đồng độc lập
    matched_so_hop_dong = ""
    for shd_kw in keyword_shd:
        if shd_kw and keyword_in_text(shd_kw, full_text_raw):
            matched_so_hop_dong = extract_full_shd(shd_kw, full_text_raw)
            break

    # Dò keyword dịch vụ độc lập
    matched_keyword = None
    matched_service = "Không xác định"
    source = None

    for keyword, services in keyword_service_raw.items():
        if keyword and keyword_in_text(keyword, full_text_raw):
            matched_keyword = keyword
            matched_service = services[0]
            source = "content (raw)"
            break

    if not matched_keyword:
        for keyword, services in keyword_service_clean.items():
            if keyword and keyword_in_text(keyword, full_text_clean):
                matched_keyword = keyword
                matched_service = services[0]
                source = "content (cleaned)"
                break

    return {
        "caseID": caseID,
        "matched_so_hop_dong": matched_so_hop_dong,
        "matched_keyword": matched_keyword,
        "matched_service": matched_service,
        "source": source
    }

# Test
# if __name__ == "__main__":
#     caseID = "CA202504250285"
#     input_title = "Hi FPT] SGACU3915 - Không nhận được OTP"
#     input_content = """
#     Dear team,
#     KT gửi logs từ nhà mạng.

#     FPT 84917890123 2025-05-02 11:13:40 250502111338 thành công
#     FPT 84917890123 2025-05-02 11:10:26 250502111024 thành công
#     """

#     result = classify_service(input_title, input_content, caseID)
#     print("Số hợp đồng khớp:", result["matched_so_hop_dong"])
#     print("Keyword khớp:", result["matched_keyword"])
#     print("Dịch vụ xác định:", result["matched_service"])
#     print("Nguồn:", result["source"])
