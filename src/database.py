import pandas as pd
from sqlalchemy import create_engine
import random

def init_database():
    engine = create_engine('sqlite:///ihub_database.db')

    mail_df = pd.DataFrame(columns=["id", "caseID", "title", "body", "date", "status"]) 
    mail_df.to_sql('mail_table', con=engine, if_exists='replace', index=False)

    history_df = pd.DataFrame(columns=["mail_id", "caseID", "title", "body", "cmt", "timestamp", "status"]) 
    history_df.to_sql('history_table', con=engine, if_exists='replace', index=False)

    # return df

def add_data_to_database(path_data):
    engine = create_engine('sqlite:///ihub_database.db')
    df_new = pd.read_csv(path_data)

    # Thêm dữ liệu vào bảng, đảm bảo không trùng lặp
    existing_data = pd.read_sql_table('dskh_table', engine)
    combined_data = pd.concat([existing_data, df_new]).drop_duplicates()

    combined_data.to_sql('dskh_table', con=engine, if_exists='replace', index=False)

def get_mail():
    engine = create_engine('sqlite:///ihub_database.db')
    return pd.read_sql_table('mail_table', engine)

def change_status(mail_id, cmt, date, status):
    engine = create_engine('sqlite:///ihub_database.db')
    mail_df = pd.read_sql_table('mail_table', engine)
    
    if mail_id not in mail_df["id"].values:
        return {"error": "Mail ID không tồn tại"}
    
    # Cập nhật trạng thái mới
    mail_df.loc[mail_df["id"] == mail_id, "status"] = status
    mail_df.to_sql('mail_table', con=engine, if_exists='replace', index=False)

    # Lấy lại thông tin mail vừa cập nhật
    mail_info = mail_df[mail_df["id"] == mail_id].iloc[0]
    
    # Lưu vào bảng lịch sử
    save_history_table(
        mail_id=mail_info["id"],
        caseID=mail_info["caseID"],
        title=mail_info["title"],
        body=mail_info["body"],
        cmt=cmt,
        date=date,
        status=status
    )

    return {"message": f"Mail ID {mail_id} đã được cập nhật trạng thái thành '{status}'"}

def delete_mailID(mail_id, date):
    engine = create_engine('sqlite:///ihub_database.db')
    mail_df = pd.read_sql_table('mail_table', engine)
    
    if mail_id not in mail_df["id"].values:
        return {"error": "Mail ID không tồn tại"}

    mail_info = mail_df[mail_df["id"] == mail_id].iloc[0]
    save_history_table(mail_info["id"], mail_info["caseID"], mail_info["title"], mail_info["body"], "", date, "deleted")
    mail_df = mail_df[mail_df["id"] != mail_id]
    mail_df.to_sql('mail_table', con=engine, if_exists='replace', index=False)

    return {"message": f"Mail ID {mail_id} đã được xóa"}

def delete_historyID(history_id):
    engine = create_engine('sqlite:///ihub_database.db')
    
    history_df = pd.read_sql_table('history_table', engine)
    if history_id not in history_df["mail_id"].values:
        return {"error": "History ID không tồn tại"}

    # Xóa lịch sử khỏi bảng history_table
    history_df = history_df[history_df["mail_id"] != history_id]
    history_df.to_sql('history_table', con=engine, if_exists='replace', index=False)

    return {"message": f"History ID {history_id} đã được xóa"}

def generate_unique_id(engine):
    """Tạo ID theo định dạng 'CAxxxxx' và kiểm tra trùng lặp."""
    existing_ids = set(pd.read_sql_table('mail_table', con=engine)['id'])

    while True:
        new_id = f"CA{random.randint(10000, 99999)}"
        if new_id not in existing_ids:
            return new_id
        
def save_mail_table(caseID, title, body, date):
    engine = create_engine('sqlite:///ihub_database.db')

    # Tạo ID ngẫu nhiên theo định dạng "CAxxxxx"
    new_id = generate_unique_id(engine)

    # Tạo DataFrame mới
    mail_df = pd.DataFrame([{
        "id": new_id,
        "caseID": caseID,
        "title": title,
        "body": body,  
        "date": date,
        "status": "Mới"
    }])

    # Ghi vào database
    mail_df.to_sql('mail_table', con=engine, if_exists='append', index=False)

def save_history_table(mail_id, caseID, title, body, cmt, date, status):
    engine = create_engine('sqlite:///ihub_database.db')

    # Tạo DataFrame mới
    history_df = pd.DataFrame([{
        "mail_id": mail_id,
        "caseID": caseID,
        "title": title,
        "body": body,
        "cmt": cmt,
        "timestamp": date,  
        "status": status,
    }])

    # Ghi vào database
    history_df.to_sql('history_table', con=engine, if_exists='append', index=False)

def get_history():
    engine = create_engine('sqlite:///ihub_database.db')
    return pd.read_sql_table('history_table', engine)

# init_database()
