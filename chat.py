from ollama import Client

# Kết nối tới Ollama
client = Client(host='http://103.20.97.111:5050')

# Nội dung email cần trích xuất thông tin
email_content = """
Dear HPAP,

Nhờ hỗ trợ sự cố. SGIDA0165, Internet - FTTH, Nguyễn Văn A - Phú Minh, Sóc Sơn, Hà Nội  

Trân trọng,  
Người thuê dịch vụ wifi6 sacotebank
"""

# Gửi tin nhắn và nhận phản hồi từ Ollama
response = client.chat(
    model='llama3.2',  # Thay bằng tên model bạn đang dùng trên Ollama
    messages=[
        {'role': 'system', 'content': "Bạn là một trợ lý AI có nhiệm vụ trích xuất thông tin từ email."},
        {'role': 'user', 'content': f"""
Hãy trích xuất các thông tin quan trọng sau (nếu có) từ nội dung email bên dưới:
- **Số hợp đồng** (`so_hop_dong`)  
- **Loại dịch vụ** (`loai_dv`), hãy đọc nội dung và xác định xem có loại dịch vụ nào tương xứng không, chỉ chấp nhận một trong các giá trị sau:
  ["SDwan+FTTH", "Cloud connect", "SD WAN_ILL", "Truyền số liệu - P2P", 
   "Truyền số liệu - Carier Ethernet", "Truyền số liệu - MPLS", "Truyen dan - IPLC", 
   "Truyen dan - IEPL", "Truyen dan - SDH", "Truyen dan - WDM", "Internet - NIX Only", 
   "Internet - IP Transit", "Internet - GIA NIX", "Internet - GIA Only", "Internet - Peering", 
   "Internet - 3G", "Internet - FTTH", "SDWAN70", "SDWAN40", "SDWAN120", "SDWAN200"]
- **Tên khách hàng** (`ten_khach_hang`)  
- **Địa chỉ** (`dia_chi`)  
         
**Yêu cầu quan trọng:**  
1. Nếu không tìm thấy thông tin, trả về '' thay vì đoán.  
2. Bỏ qua chữ ký và phần không liên quan trong email.  
3. Trả kết quả dưới dạng JSON hợp lệ theo format sau: 
         
```json
{{
    "so_hop_dong": "<SGIDA0165 hoặc ''>",
    "loai_dv": "<Internet cáp quang hoặc ''>",
    "ten_khach_hang": "<tên khách hàng hoặc ''>",
    "dia_chi": "<Phú Minh, Sóc Sơn, Hà Nội hoặc ''>"
}}"""}])


         