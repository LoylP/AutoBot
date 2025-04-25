import pandas as pd
from sqlalchemy import create_engine
import random

def init_database():
    engine = create_engine('sqlite:///ihub_database.db')
    # df = pd.read_csv('/home/phuc/Dev/AutoBot/data/LL.csv')
    # df.to_sql('dskh_table', con=engine, if_exists='replace', index=False)


    mail_df = pd.DataFrame(columns=["id", "mail", "title", "body", "date", "status"]) 
    mail_df.to_sql('mail_table', con=engine, if_exists='replace', index=False)

    history_df = pd.DataFrame(columns=["mail_id", "mail", "cmt", "timestamp", "status"]) 
    history_df.to_sql('history_table', con=engine, if_exists='replace', index=False)

    # return df

def get_dskh_data():
    engine = create_engine('sqlite:///ihub_database.db')
    return pd.read_sql_table('dskh_table', engine)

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

def transfer_mail(mail_id, cmt, date):
    engine = create_engine('sqlite:///ihub_database.db')
    mail_df = pd.read_sql_table('mail_table', engine)
    
    if mail_id not in mail_df["id"].values:
        return {"error": "Mail ID không tồn tại"}
    
    mail_df.loc[mail_df["id"] == mail_id, "status"] = "Phân công"

    mail_df.to_sql('mail_table', con=engine, if_exists='replace', index=False)

    mail_info = mail_df[mail_df["id"] == mail_id].iloc[0]
    save_history_table(mail_info["id"], mail_info["mail"], cmt, date, "finished")

    return {"message": f"Mail ID {mail_id} đã phân công"}

def finish_mail(mail_id, cmt, date):
    engine = create_engine('sqlite:///ihub_database.db')
    mail_df = pd.read_sql_table('mail_table', engine)
    
    if mail_id not in mail_df["id"].values:
        return {"error": "Mail ID không tồn tại"}
    
    mail_df.loc[mail_df["id"] == mail_id, "status"] = "Hoàn thành"

    mail_df.to_sql('mail_table', con=engine, if_exists='replace', index=False)

    mail_info = mail_df[mail_df["id"] == mail_id].iloc[0]
    save_history_table(mail_info["id"], mail_info["mail"], cmt, date, "finished")

    return {"message": f"Mail ID {mail_id} đã hoàn thành"}

def delete_mailID(mail_id, date):
    engine = create_engine('sqlite:///ihub_database.db')
    mail_df = pd.read_sql_table('mail_table', engine)
    
    if mail_id not in mail_df["id"].values:
        return {"error": "Mail ID không tồn tại"}

    mail_info = mail_df[mail_df["id"] == mail_id].iloc[0]
    save_history_table(mail_info["id"], mail_info["mail"], "", date, "deleted")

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
        
def save_mail_table(mail, title, body, date):
    engine = create_engine('sqlite:///ihub_database.db')

    # Tạo ID ngẫu nhiên theo định dạng "CAxxxxx"
    new_id = generate_unique_id(engine)

    # Tạo DataFrame mới
    mail_df = pd.DataFrame([{
        "id": new_id,
        "mail": mail,
        "title": title,
        "body": body,  
        "date": date,
        "status": "Mới"
    }])

    # Ghi vào database
    mail_df.to_sql('mail_table', con=engine, if_exists='append', index=False)

def save_history_table(mail_id, mail, cmt, date, status):
    engine = create_engine('sqlite:///ihub_database.db')

    # Tạo DataFrame mới
    history_df = pd.DataFrame([{
        "mail_id": mail_id,
        "mail": mail,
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
