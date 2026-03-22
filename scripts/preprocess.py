import json
import os
import re

def clean_and_chunk():
    raw_path = "data/raw/"
    processed_path = "data/processed/"
    processed_data = []

    bank_files = ["ameria.txt", "vtb.txt", "fastbank.txt"]

    for filename in bank_files:
        file_path = os.path.join(raw_path, filename)
        if os.path.exists(file_path):
            with open(file_path, "r", encoding="utf-8") as f:
                content = f.read()
                
                # Բաժանում ենք տեքստը ըստ վերնագրերի
                # Ակնկալվում է, որ ֆայլում կլինեն ---Credits--- և նմանատիպ նշումներ
                parts = re.split(r'---(Credits|Deposits|Branches)---', content)
                
                # parts[0]-ը սովորաբար դատարկ է լինում վերնագրից առաջ
                for i in range(1, len(parts), 2):
                    category = parts[i]
                    text_content = parts[i+1].strip()
                    
                    if text_content:
                        processed_data.append({
                            "bank": filename.replace(".txt", ""),
                            "type": category,
                            "info": text_content
                        })

    if not os.path.exists(processed_path):
        os.makedirs(processed_path)

    with open(os.path.join(processed_path, "chunks.json"), "w", encoding="utf-8") as f:
        json.dump(processed_data, f, ensure_ascii=False, indent=4)
    print("Տվյալները հաջողությամբ թարմացվեցին բոլոր 3 բաժինների համար:")

if __name__ == "__main__":
    clean_and_chunk()