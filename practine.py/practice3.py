# convert_simple.py
# 整合程式：可處理長度、溫度、重量三種轉換

print("=== 度量衡轉換程式 ===")  # 顯示程式標題
print("1. 長度轉換（公里 ↔ 英里）")  # 提示選項 1：長度轉換
print("2. 溫度轉換（攝氏 → 華氏）")  # 提示選項 2：溫度轉換
print("3. 重量轉換（公斤 ↔ 磅）")  # 提示選項 3：重量轉換

choice = input("請輸入選項 (1/2/3): ")  # 讀取使用者輸入的選項

if choice == "1":  # 如果選擇 1：長度轉換
    sub = input("輸入 K 表示公里轉英里，輸入 M 表示英里轉公里: ").upper()  # 讀取子選項
    if sub == "K":  # 如果選 K
        km = float(input("請輸入公里數: "))  # 輸入公里數
        mile = km * 0.621371  # 公里轉英里的公式
        print(f"{km} 公里 = {mile:.2f} 英里")  # 輸出轉換結果
    elif sub == "M":  # 如果選 M
        mile = float(input("請輸入英里數: "))  # 輸入英里數
        km = mile / 0.621371  # 英里轉公里的公式
        print(f"{mile} 英里 = {km:.2f} 公里")  # 輸出轉換結果
    else:
        print("輸入錯誤！")  # 如果不是 K 或 M，就提示錯誤

elif choice == "2":  # 如果選擇 2：溫度轉換
    c = float(input("請輸入攝氏溫度: "))  # 輸入攝氏數值
    f = (c * 9/5) + 32  # 攝氏轉華氏的公式
    print(f"{c} ℃ = {f:.2f} ℉")  # 輸出轉換結果

elif choice == "3":  # 如果選擇 3：重量轉換
    sub = input("輸入 K 表示公斤轉磅，輸入 L 表示磅轉公斤: ").upper()  # 讀取子選項
    if sub == "K":  # 如果選 K
        kg = float(input("請輸入公斤數: "))  # 輸入公斤數
        lb = kg * 2.20462  # 公斤轉磅的公式
        print(f"{kg} 公斤 = {lb:.2f} 磅")  # 輸出轉換結果
    elif sub == "L":  # 如果選 L
        lb = float(input("請輸入磅數: "))  # 輸入磅數
        kg = lb / 2.20462  # 磅轉公斤的公式
        print(f"{lb} 磅 = {kg:.2f} 公斤")  # 輸出轉換結果
    else:
        print("輸入錯誤！")  # 如果不是 K 或 L，就提示錯誤

else:  
    print("沒有這個選項！")  # 如果不是 1/2/3，就提示錯誤
